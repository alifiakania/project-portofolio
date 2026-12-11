---
license: llama3.1

language:
  - id

base_model:
  - meta-llama/Llama-3.1-8B-Instruct

pipeline_tag: text-generation

library_name: transformers

tags:
  - mathematics
  - education
  - tutoring
  - reasoning
  - problem-solving
  - scaffolding
  - indonesian

model-index:
  - name: Math Scaffolding LLaMA 8B
    results:
      - task:
          type: text-generation
          name: Mathematical Scaffolding Generation
        dataset:
          type: custom
          name: Mathematics Scaffolding Evaluation Set
        metrics:
          - type: accuracy
            value: 27.13
            name: Exact Scaffolding Accuracy (%)

          - type: bleu
            value: 0.072
            name: BLEU

          - type: rouge
            value: 0.3126
            name: ROUGE-L

          - type: perplexity
            value: 3.4329
            name: Perplexity
---