#  Prompt Engineering Lab

A systematic prompt engineering experiment across three state-of-the-art OpenAI models, designed to find the best prompt technique for a real-world business task.

**Task:** Bug Report Triage  
**Models:** gpt-5.5 · gpt-5.4 · gpt-5.4-mini  
**Total API calls:** 30 (10 prompts × 3 models)  

---

## Repository Structure

```
prompt-engineering-lab/
├── prompts/                        ← 10 prompt files
│   ├── prompt_01_zeroshot.txt
│   ├── prompt_02_zeroshot_format.txt
│   ├── prompt_03_oneshot.txt
│   ├── prompt_04_fewshot.txt
│   ├── prompt_05_cot.txt
│   ├── prompt_06_system_persona.txt
│   ├── prompt_07_role.txt
│   ├── prompt_08_role_fewshot.txt
│   ├── prompt_09_system_cot.txt
│   └── prompt_10_optimised.txt
├── outputs/                        ← 30 raw API responses as JSON
├── scores.csv                      ← full scoring sheet with token/cost log
├── prompts_library.md              ← documented library with full analysis
├── run_experiment.py               ← script that runs all 30 API calls
├── .env                            ← API key (never committed)
├── .gitignore
└── README.md
```

---

##  Setup Instructions

### 1. Clone the repository
```bash
git clone https://github.com/YOUR_USERNAME/prompt-engineering-lab
cd prompt-engineering-lab
```

### 2. Install dependencies
```bash
pip install openai python-dotenv
```

### 3. Set up your API key
Create a `.env` file in the root folder:
```
OPENAI_API_KEY=your_openai_api_key_here
```
>  Never commit your `.env` file. It is listed in `.gitignore`.

### 4. Run the experiment
```bash
python run_experiment.py
```

This will:
- Read all 10 prompt files from `/prompts`
- Run each prompt across all 3 models (30 API calls total)
- Save each response as a JSON file in `/outputs`
- Generate `scores.csv` with token usage and latency per call

---

##  Summary of Findings

### Best Performing Combination
**gpt-5.4-mini + Prompt 08 (Role + Few-shot)** — perfect score of 5.0/5.0

### Technique Rankings (by average score)

| Rank | Technique | Avg Score |
|------|-----------|-----------|
| 1 | Prompt 10 — Optimised best-shot | 4.80 |
| 2 | Prompt 08 — Role + few-shot | 4.73 |
| 3 | Prompt 02 — Zero-shot with format | 4.67 |
| 4 | Prompt 05 — Chain-of-thought | 4.27 |
| 5 | Prompt 06 — System persona | 4.20 |
| 6 | Prompt 04 — Few-shot | 4.00 |
| 7 | Prompt 03 — One-shot | 3.93 |
| 8 | Prompt 09 — System + CoT | 3.93 |
| 9 | Prompt 07 — Role prompting | 3.87 |
| 10 | Prompt 01 — Zero-shot baseline | 3.33 |

### Key Insights
- **Format instructions are the single biggest quality boost** — Prompt 01 → Prompt 02 jumped scores from 3.33 to 4.67
- **gpt-5.4-mini matches gpt-5.5** on well-engineered prompts at a fraction of the cost
- **Total experiment cost** — gpt-5.5: ~$0.25 | gpt-5.4: ~$0.11 | gpt-5.4-mini: ~$0.002 across all 30 calls
- **gpt-5.5 is NOT worth the premium** for structured tasks — 4.83× slower, 125× more expensive ($0.025 vs $0.0002 per call), same quality on good prompts
- **Few-shot examples act as a natural token limiter** — gpt-5.5 went from 1,694 tokens (role only) to 242 tokens (role + few-shot)
- **gpt-5.5 requires special token handling** — fails silently on CoT prompts with low `max_completion_tokens`

### Production Recommendation
Ship **gpt-5.4-mini + Prompt 08** for real-time bug triage:
- Fastest latency (1.6s)
- - Lowest cost (~$0.00009 per call / ~$0.90 per 10,000 calls)
- Perfect scores across all 5 dimensions
- No special token handling required

---

## Scoring Dimensions

Each output was scored on a 1–5 scale across 5 dimensions:

| Dimension | What was evaluated |
|-----------|-------------------|
| Task completion | Did it fully triage the bug? |
| Output format | Did it follow the requested format? |
| Factual accuracy | Was the technical analysis correct? |
| Instruction following | Did it do exactly what was asked? |
| Conciseness | Was it clear and appropriately brief? |

---

## Key Technical Findings

### gpt-5.5 Token Behaviour
gpt-5.5 is a reasoning model that uses tokens internally before writing output. When `max_completion_tokens` was set to 500, complex prompts (CoT, system persona, role) returned empty output — the model exhausted its budget on internal reasoning. Fix: set `max_completion_tokens=2000` for gpt-5.5.

### gpt-5.5 Temperature Restriction
gpt-5.5 does not support custom temperature values — it was tested at the API default (1), introducing slight variability in its outputs compared to gpt-5.4 and gpt-5.4-mini which were both tested at temperature=0 for full reproducibility.

### Role Prompting Verbosity
Assigning an expert persona dramatically increases response length across all models. gpt-5.5 produced 1,694 tokens on a role prompt vs 242 tokens when paired with few-shot examples. Always combine role prompting with format constraints or examples in production.

### Prompt Engineering > Model Choice
The performance gap between models narrows as prompt quality improves. On the optimised prompt (10), all three models scored identically at 4.8 — proving that **prompt engineering delivers higher ROI than upgrading to a more expensive model**.

---

## Author
**Grishma Gee George**  
AI Engineering Intern  
Beinex  

