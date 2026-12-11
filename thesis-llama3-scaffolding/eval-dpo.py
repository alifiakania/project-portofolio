import os
import json
import torch
import re
from tqdm.auto import tqdm

from transformers import (
    AutoTokenizer,
    AutoModelForCausalLM,
    BitsAndBytesConfig,
    GenerationConfig
)
from peft import PeftModel

# =====================================================
# 1. KONFIGURASI PATH
# =====================================================
BASE_MODEL_PATH = "SFT"
DPO_ADAPTER_PATH = "DPO"
TEST_FILE = "test.json"

# ======================================================
# LOAD TOKENIZER
# ======================================================

tokenizer = AutoTokenizer.from_pretrained(BASE_MODEL_PATH)
if tokenizer.pad_token is None:
    tokenizer.pad_token = tokenizer.eos_token

print("Memuat Base Model (SFT) untuk T4...")
# PERUBAHAN 1: bnb_4bit_compute_dtype diubah dari bfloat16 menjadi float16
bnb_config = BitsAndBytesConfig(
    load_in_4bit=True,
    bnb_4bit_quant_type="nf4",
    bnb_4bit_compute_dtype=torch.float16,
    bnb_4bit_use_double_quant=True,
)

# PERUBAHAN 2: Hapus flash_attention_2, ganti dengan sdpa
base_model = AutoModelForCausalLM.from_pretrained(
    BASE_MODEL_PATH,
    quantization_config=bnb_config,
    device_map="auto",
    attn_implementation="sdpa"
)

print("Memuat LoRA Adapter (DPO)...")
model = PeftModel.from_pretrained(base_model, DPO_ADAPTER_PATH)

model.generation_config = GenerationConfig(
    do_sample=False,
    temperature=0.3,
    top_p=None
)
model.eval()

# ======================================================
# CHECK ADAPTER
# ======================================================

print("=" * 80)
print("MODEL TYPE")
print(type(model))

print("=" * 80)
print("ACTIVE ADAPTER")
print(model.active_adapters)

# ======================================================
# LOAD TRAIN SAMPLE
# ======================================================

with open(TEST_FILE, "r", encoding="utf-8") as f:
    train_data = json.load(f)

sample = train_data[2]

question = sample["prompt"]
ground_truth = sample["response"]

# ======================================================
# CHAT TEMPLATE (MANUAL SESUAI FORMAT TRAINING DPO)
# ======================================================

# Definisikan SYSTEM_PROMPT yang sama persis seperti saat training DPO
SYSTEM_PROMPT = """
Selesaikan soal matematika berikut secara bertahap.

Aturan:
1. Tulis langkah penyelesaian secara runtut dan benar.
2. Jangan melewati perhitungan penting.
3. Jawaban akhir HARUS ditulis dengan format:

<jawaban akhir>hasil</jawaban akhir>

5. Setelah menulis </jawaban akhir>, hentikan respons.
""".strip()

# Susun prompt dengan format Llama 3 Instruct yang persis seperti saat training
formatted_prompt = (
    "<|begin_of_text|>"
    "<|start_header_id|>system<|end_header_id|>\n"
    f"{SYSTEM_PROMPT}"
    "<|eot_id|>"
    "<|start_header_id|>user<|end_header_id|>\n"
    f"{question}"
    "<|eot_id|>"
    "<|start_header_id|>assistant<|end_header_id|>\n"
)

# Lakukan tokenisasi langsung dari string manual di atas
inputs = tokenizer(
    formatted_prompt,
    return_tensors="pt"
).to(model.device)

# Hitung panjang input token untuk pemotongan output nanti
input_length = inputs["input_ids"].shape[1]

# ======================================================
# GENERATE
# ======================================================
eot_token_id = tokenizer.convert_tokens_to_ids("<|eot_id|>")
with torch.inference_mode():
    # KOREKSI 2: Gunakan operator ** untuk membongkar kamus BatchEncoding
    outputs = model.generate(
        **inputs,
        max_new_tokens=300,
        do_sample=False,
        repetition_penalty=1.1,
        pad_token_id=tokenizer.eos_token_id,
        eos_token_id=eot_token_id
    )

# ======================================================
# DECODE
# ======================================================

generated_tokens = outputs[0][input_length:]

prediction = tokenizer.decode(
    generated_tokens,
    skip_special_tokens=True
)

# ======================================================
# PRINT
# ======================================================

print("\n")
print("=" * 80)
print("PROMPT")
print("=" * 80)
print(question)

print("\n")
print("=" * 80)
print("GROUND TRUTH")
print("=" * 80)
print(ground_truth)

print("\n")
print("=" * 80)
print("MODEL OUTPUT")
print("=" * 80)
print(prediction)