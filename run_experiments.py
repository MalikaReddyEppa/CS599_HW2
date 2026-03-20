"""
CS 599 - Homework Assignment #2
Run All Prompting Experiments on GPT-4o and Llama 3.1 8B

Usage:
    pip install openai
    export OPENAI_API_KEY="your-openai-key"

    For Llama 3.1 8B, this script uses the Groq API (free tier available):
    pip install groq
    export GROQ_API_KEY="your-groq-key"

    python run_experiments.py
"""

import os
import json
import time
import random
from collections import Counter
from questions import QUESTIONS, FEW_SHOT_EXAMPLES

# ---- API Client Setup ----

def get_openai_client():
    """Initialize OpenAI client for GPT-4o."""
    from openai import OpenAI
    api_key = os.environ.get("OPENAI_API_KEY")
    if not api_key:
        raise ValueError("Set OPENAI_API_KEY environment variable")
    return OpenAI(api_key=api_key)


def get_groq_client():
    """Initialize Groq client for Llama 3.1 8B."""
    from groq import Groq
    api_key = os.environ.get("GROQ_API_KEY")
    if not api_key:
        raise ValueError("Set GROQ_API_KEY environment variable")
    return Groq(api_key=api_key)


# ---- Prompt Builders ----

def format_question(q):
    """Format a single question with its options."""
    opts = "\n".join([f"{k}) {v}" for k, v in q["options"].items()])
    return f"Question: {q['question']}\n{opts}"


def build_zero_shot_prompt(q):
    """Build a zero-shot prompt for a question."""
    return (
        "Answer the following multiple-choice question. "
        "Provide only the letter of the correct answer.\n\n"
        f"{format_question(q)}"
    )


def build_role_prompt(q):
    """Build a role-assignment prompt for a question."""
    role = (
        "You are a senior network engineer with 15 years of experience in "
        "designing and managing enterprise-scale computer networks. You hold "
        "CCNP and CCIE certifications and have deep expertise in TCP/IP, "
        "routing protocols, network security, and wireless technologies."
    )
    return (
        f"{role}\n\n"
        "Answer the following multiple-choice question using your expert "
        "knowledge. Provide only the letter of the correct answer.\n\n"
        f"{format_question(q)}"
    )


def build_few_shot_prompt(q, num_examples):
    """Build a few-shot prompt with the specified number of examples."""
    examples = FEW_SHOT_EXAMPLES[:num_examples]

    prompt = (
        "Answer each multiple-choice question by providing only the letter "
        "of the correct answer. Here are some examples:\n\n"
    )

    for i, ex in enumerate(examples, 1):
        opts = "\n".join([f"{k}) {v}" for k, v in ex["options"].items()])
        prompt += f"Example {i}: {ex['question']}\n{opts}\nAnswer: {ex['answer']}\n\n"

    prompt += f"Now answer this question:\n{format_question(q)}"
    return prompt


def build_few_shot_prompt_ordered(q, example_order):
    """Build a few-shot prompt with examples in a specific order."""
    examples = [FEW_SHOT_EXAMPLES[i] for i in example_order]

    prompt = (
        "Answer each multiple-choice question by providing only the letter "
        "of the correct answer. Here are some examples:\n\n"
    )

    for i, ex in enumerate(examples, 1):
        opts = "\n".join([f"{k}) {v}" for k, v in ex["options"].items()])
        prompt += f"Example {i}: {ex['question']}\n{opts}\nAnswer: {ex['answer']}\n\n"

    prompt += f"Now answer this question:\n{format_question(q)}"
    return prompt


def build_self_consistency_prompt(q):
    """Build a self-consistency prompt (with step-by-step reasoning)."""
    return (
        "Answer the following multiple-choice question. Think through it "
        "step by step, then provide the letter of the correct answer.\n\n"
        f"{format_question(q)}"
    )


# ---- Model Query Functions ----

def query_gpt4o(client, prompt, temperature=0.0):
    """Query GPT-4o and return the response letter."""
    try:
        response = client.chat.completions.create(
            model="gpt-4o",
            messages=[{"role": "user", "content": prompt}],
            temperature=temperature,
            max_tokens=100,
        )
        answer = response.choices[0].message.content.strip()
        # Extract just the letter (A, B, C, or D)
        for char in answer.upper():
            if char in "ABCD":
                return char
        return answer[0].upper() if answer else "?"
    except Exception as e:
        print(f"  [GPT-4o Error] {e}")
        return "?"


def query_llama(client, prompt, temperature=0.0):
    """Query Llama 3.1 8B via Groq and return the response letter."""
    try:
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[{"role": "user", "content": prompt}],
            temperature=temperature,
            max_tokens=100,
        )
        answer = response.choices[0].message.content.strip()
        for char in answer.upper():
            if char in "ABCD":
                return char
        return answer[0].upper() if answer else "?"
    except Exception as e:
        print(f"  [Llama Error] {e}")
        return "?"


# ---- Experiment Runners ----

def run_experiment_1(openai_client, groq_client):
    """Experiment 1: Role Assignment."""
    print("\n" + "=" * 60)
    print("EXPERIMENT 1: Role Assignment")
    print("=" * 60)

    results = {
        "gpt4o_no_role": [],
        "gpt4o_with_role": [],
        "llama_no_role": [],
        "llama_with_role": [],
    }

    for q in QUESTIONS:
        print(f"  Q{q['id']}...", end=" ", flush=True)

        # GPT-4o without role
        prompt = build_zero_shot_prompt(q)
        ans = query_gpt4o(openai_client, prompt)
        results["gpt4o_no_role"].append({"id": q["id"], "predicted": ans, "correct": q["answer"]})

        # GPT-4o with role
        prompt = build_role_prompt(q)
        ans = query_gpt4o(openai_client, prompt)
        results["gpt4o_with_role"].append({"id": q["id"], "predicted": ans, "correct": q["answer"]})

        # Llama without role
        prompt = build_zero_shot_prompt(q)
        ans = query_llama(groq_client, prompt)
        results["llama_no_role"].append({"id": q["id"], "predicted": ans, "correct": q["answer"]})

        # Llama with role
        prompt = build_role_prompt(q)
        ans = query_llama(groq_client, prompt)
        results["llama_with_role"].append({"id": q["id"], "predicted": ans, "correct": q["answer"]})

        print("done")
        time.sleep(0.5)  # Rate limiting

    return results


def run_experiment_2(openai_client, groq_client):
    """Experiment 2: Zero-Shot vs Few-Shot (2, 5, 10)."""
    print("\n" + "=" * 60)
    print("EXPERIMENT 2: Zero-Shot vs Few-Shot")
    print("=" * 60)

    shot_counts = [0, 2, 5, 10]
    results = {}

    for n_shots in shot_counts:
        key_gpt = f"gpt4o_{n_shots}shot"
        key_llama = f"llama_{n_shots}shot"
        results[key_gpt] = []
        results[key_llama] = []

        print(f"\n  Running {n_shots}-shot...")

        for q in QUESTIONS:
            print(f"    Q{q['id']}...", end=" ", flush=True)

            if n_shots == 0:
                prompt = build_zero_shot_prompt(q)
            else:
                prompt = build_few_shot_prompt(q, n_shots)

            # GPT-4o
            ans = query_gpt4o(openai_client, prompt)
            results[key_gpt].append({"id": q["id"], "predicted": ans, "correct": q["answer"]})

            # Llama
            ans = query_llama(groq_client, prompt)
            results[key_llama].append({"id": q["id"], "predicted": ans, "correct": q["answer"]})

            print("done")
            time.sleep(0.5)

    return results


def run_experiment_3(groq_client):
    """Experiment 3: Sample Order in Few-Shot (Llama 3.1 8B only)."""
    print("\n" + "=" * 60)
    print("EXPERIMENT 3: Sample Order (Llama 3.1 8B)")
    print("=" * 60)

    # Three orderings of the first 5 examples
    orders = {
        "order_a": [0, 1, 2, 3, 4],  # Easy to Hard (original)
        "order_b": [3, 4, 2, 1, 0],  # Hard to Easy (reversed)
        "order_c": [2, 0, 4, 1, 3],  # Shuffled
    }

    results = {}

    for order_name, order_indices in orders.items():
        results[order_name] = []
        print(f"\n  Running {order_name} (indices: {order_indices})...")

        for q in QUESTIONS:
            print(f"    Q{q['id']}...", end=" ", flush=True)

            prompt = build_few_shot_prompt_ordered(q, order_indices)
            ans = query_llama(groq_client, prompt)
            results[order_name].append({"id": q["id"], "predicted": ans, "correct": q["answer"]})

            print("done")
            time.sleep(0.5)

    return results


def run_experiment_4(openai_client, groq_client, num_runs=5):
    """Experiment 4: Self-Consistency Prompting."""
    print("\n" + "=" * 60)
    print(f"EXPERIMENT 4: Self-Consistency ({num_runs} runs)")
    print("=" * 60)

    results = {
        "gpt4o_runs": [],  # List of lists (one per question)
        "llama_runs": [],
    }

    for q in QUESTIONS:
        print(f"  Q{q['id']}...", end=" ", flush=True)

        gpt_answers = []
        llama_answers = []

        for run in range(num_runs):
            prompt = build_self_consistency_prompt(q)

            # Query with temperature=0.7 for variability
            ans = query_gpt4o(openai_client, prompt, temperature=0.7)
            gpt_answers.append(ans)

            ans = query_llama(groq_client, prompt, temperature=0.7)
            llama_answers.append(ans)

            time.sleep(0.3)

        results["gpt4o_runs"].append({
            "id": q["id"],
            "correct": q["answer"],
            "runs": gpt_answers,
            "majority": Counter(gpt_answers).most_common(1)[0][0],
        })

        results["llama_runs"].append({
            "id": q["id"],
            "correct": q["answer"],
            "runs": llama_answers,
            "majority": Counter(llama_answers).most_common(1)[0][0],
        })

        print(f"GPT={gpt_answers} Llama={llama_answers}")

    return results


# ---- Analysis Functions ----

def compute_accuracy(result_list):
    """Compute accuracy from a list of {predicted, correct} dicts."""
    correct = sum(1 for r in result_list if r["predicted"] == r["correct"])
    total = len(result_list)
    return correct, total, (correct / total * 100) if total > 0 else 0


def compute_self_consistency_accuracy(run_list):
    """Compute accuracy using majority vote from self-consistency runs."""
    correct = sum(1 for r in run_list if r["majority"] == r["correct"])
    total = len(run_list)
    return correct, total, (correct / total * 100) if total > 0 else 0


def print_results_table(label, result_list):
    """Print a formatted results table."""
    correct, total, acc = compute_accuracy(result_list)
    print(f"  {label}: {correct}/{total} ({acc:.1f}%)")

    # Show wrong answers
    wrong = [r for r in result_list if r["predicted"] != r["correct"]]
    if wrong:
        print(f"    Wrong answers:")
        for r in wrong:
            print(f"      Q{r['id']}: predicted={r['predicted']}, correct={r['correct']}")


# ---- Main ----

def main():
    print("CS 599 Homework #2: Prompting Experiments")
    print("=" * 60)

    # Initialize API clients
    openai_client = get_openai_client()
    groq_client = get_groq_client()

    all_results = {}

    # Experiment 1: Role Assignment
    exp1 = run_experiment_1(openai_client, groq_client)
    all_results["experiment_1"] = exp1

    print("\n--- Experiment 1 Results ---")
    for key, data in exp1.items():
        print_results_table(key, data)

    # Experiment 2: Zero-Shot vs Few-Shot
    exp2 = run_experiment_2(openai_client, groq_client)
    all_results["experiment_2"] = exp2

    print("\n--- Experiment 2 Results ---")
    for key, data in exp2.items():
        print_results_table(key, data)

    # Experiment 3: Sample Order
    exp3 = run_experiment_3(groq_client)
    all_results["experiment_3"] = exp3

    print("\n--- Experiment 3 Results ---")
    for key, data in exp3.items():
        print_results_table(key, data)

    # Experiment 4: Self-Consistency
    exp4 = run_experiment_4(openai_client, groq_client, num_runs=5)
    all_results["experiment_4"] = exp4

    print("\n--- Experiment 4 Results ---")
    for model in ["gpt4o_runs", "llama_runs"]:
        c, t, acc = compute_self_consistency_accuracy(exp4[model])
        print(f"  {model} (majority vote): {c}/{t} ({acc:.1f}%)")

        # Show vote distributions for wrong answers
        wrong = [r for r in exp4[model] if r["majority"] != r["correct"]]
        for r in wrong:
            print(f"    Q{r['id']}: votes={r['runs']}, majority={r['majority']}, correct={r['correct']}")

    # Save all results to JSON
    output_file = "experiment_results.json"
    with open(output_file, "w") as f:
        json.dump(all_results, f, indent=2)
    print(f"\nAll results saved to {output_file}")

    # Print summary table
    print("\n" + "=" * 60)
    print("SUMMARY TABLE")
    print("=" * 60)
    print(f"{'Technique':<25} {'GPT-4o':>10} {'Llama 3.1 8B':>15}")
    print("-" * 50)

    # Exp 1
    for label, key in [("Without Role", "no_role"), ("With Role", "with_role")]:
        g = compute_accuracy(exp1[f"gpt4o_{key}"])
        l = compute_accuracy(exp1[f"llama_{key}"])
        print(f"{label:<25} {g[0]}/{g[1]} ({g[2]:.1f}%) {l[0]}/{l[1]} ({l[2]:.1f}%)")

    # Exp 2
    for n in [0, 2, 5, 10]:
        g = compute_accuracy(exp2[f"gpt4o_{n}shot"])
        l = compute_accuracy(exp2[f"llama_{n}shot"])
        print(f"{n}-Shot{'':<20} {g[0]}/{g[1]} ({g[2]:.1f}%) {l[0]}/{l[1]} ({l[2]:.1f}%)")

    # Exp 3
    for order in ["order_a", "order_b", "order_c"]:
        l = compute_accuracy(exp3[order])
        print(f"Order {order[-1].upper():<20} {'N/A':>10} {l[0]}/{l[1]} ({l[2]:.1f}%)")

    # Exp 4
    g = compute_self_consistency_accuracy(exp4["gpt4o_runs"])
    l = compute_self_consistency_accuracy(exp4["llama_runs"])
    print(f"{'Self-Consistency':<25} {g[0]}/{g[1]} ({g[2]:.1f}%) {l[0]}/{l[1]} ({l[2]:.1f}%)")


if __name__ == "__main__":
    main()
