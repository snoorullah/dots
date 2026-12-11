# OpenRouter catalog, agentic coding filter

Snapshot 2026-12-08. [M] = fetched from public /api/v1/models and /models/{id}/endpoints, /endpoints/zdr.
Filter: tools, ctx>=64k, text->text; all :free, plus paid blended(4:1) < Claude Sonnet 5.5 ($2/$10 per M = $3.60). :batch, :tee, ~alias, vision/omni, tiny (<8B) dropped.
Blended = (4*in + out)/5 per M tokens, cheapest tool-capable endpoint. cache = input_cache_read per M. ZDR = provider on /endpoints/zdr. Data-policy (training/retention) fields NOT exposed by the endpoints API [M]; only ZDR list available.

| model | $in | $out | blend | cache rd | ctx | max out | cheapest provider (quant) | n prov | uptime 1d | ZDR | reasoning |
|---|---|---|---|---|---|---|---|---|---|---|---|
| stealth/tinsel-alpha | 0.000 | 0.000 | 0.000 | - | 1048k | 943718 | Stealth (unknown) | 1 | 99.9 | N | mand |
| recursive/flint-v1.1:free | 0.000 | 0.000 | 0.000 | - | 262k | 235929 | Recursive (bf16) | 1 | 99.8 | N | mand |
| scaledown/toolcall:free | 0.000 | 0.000 | 0.000 | - | 1000k | 900000 | ScaleDown (unknown) | 1 | 93.6 | Y | - |
| particle-ai/particle-1:free | 0.000 | 0.000 | 0.000 | - | 1048k | 943718 | Particle AI (unknown) | 1 | 99.9 | N | opt |
| nvidia/nemotron-3.5-lightning:free | 0.000 | 0.000 | 0.000 | - | 1000k | 65536 | Nvidia (nvfp4) | 1 | 100 | N | opt |
| nvidia/nemotron-3-ultra-550b-a55b:free | 0.000 | 0.000 | 0.000 | - | 1000k | 65536 | Nvidia (unknown) | 1 | 90.5 | N | opt |
| google/gemma-4-26b-a4b-it:free | 0.000 | 0.000 | 0.000 | - | 262k | 32768 | Google AI Studio (unknown) | 1 | 100 | N | opt |
| google/gemma-4-31b-it:free | 0.000 | 0.000 | 0.000 | - | 262k | 32768 | Google AI Studio (unknown) | 1 | 100 | N | opt |
| openrouter/free | - | - | 0.000 | | 200000 | | no endpoints | 0 | | | |
| mistralai/mistral-nemo | 0.017 | 0.023 | 0.019 | 0.011 | 131k | 128000 | Io Net (fp8) | 3 | 100 | Y | - |
| inclusionai/ling-3.0-flash | 0.021 | 0.063 | 0.029 | 0.004 | 262k | 32768 | Ant Digital (fp8) | 2 | 100 | Y | opt |
| openai/gpt-oss-20b | 0.017 | 0.085 | 0.031 | 0.009 | 131k | 117964 | Darkbloom (fp4) | 10 | 100 | Y | mand |
| nvidia/nemotron-3.5-lightning | 0.020 | 0.096 | 0.035 | 0.010 | 262k | 65536 | Darkbloom (int4) | 5 | 100 | Y | opt |
| thinkingmachines/inkling-2-mini | 0.025 | 0.099 | 0.040 | 0.012 | 1048k | 65536 | Darkbloom (nvfp4) | 8 | 99.9 | Y | opt |
| z-ai/glm-5.3-flash | 0.040 | 0.078 | 0.048 | 0.030 | 1048k | 131072 | Relace (fp4) | 38 | 95.4 | Y | mand |
| qwen/qwen3.7-flash | 0.030 | 0.130 | 0.050 | 0.006 | 1000k | 65536 | Alibaba (unknown) | 1 | 100 | N | opt |
| openai/gpt-oss-120b | 0.030 | 0.150 | 0.054 | 0.015 | 131k | 117964 | Near AI (fp4) | 17 | 100 | Y | mand |
| deepseek/deepseek-v4.1-flash-1017 | 0.020 | 0.200 | 0.056 | 0.001 | 1048k | 384000 | Sail Research (fp4) | 55 | 98.8 | Y | opt |
| qwen/qwen4-35b-a3b | 0.030 | 0.180 | 0.060 | 0.002 | 1048k | 65536 | PrimeIntellect (fp8) | 11 | 100 | Y | opt |
| openai/gpt-5-nano | 0.025 | 0.200 | 0.060 | 0.003 | 400k | 128000 | OpenAI (unknown) | 3 | 100 | Y | mand |
| deepseek/deepseek-v4-flash-0731 | 0.048 | 0.144 | 0.067 | 0.012 | 1048k | 384000 | DeepInfra (fp8) | 21 | 46.8 | Y | opt |
| google/gemma-4-26b-a4b-it | 0.045 | 0.163 | 0.068 | 0.012 | 262k | 235929 | Darkbloom (int4) | 12 | 100 | Y | opt |
| google/gemma-3-27b-it | 0.064 | 0.128 | 0.077 | - | 131k | 117964 | DeepInfra (fp8) | 3 | 100 | Y | - |
| tencent/hy4-flash | 0.050 | 0.200 | 0.080 | 0.003 | 1048k | 943718 | Pearl Research (fp8) | 4 | 99.5 | Y | opt |
| google/gemini-2.5-flash-lite | 0.050 | 0.200 | 0.080 | 0.005 | 1048k | 65535 | Google AI Studio (unknown) | 3 | 100 | N | opt |
| mistralai/mistral-small-3.2-24b-instruct | 0.060 | 0.160 | 0.080 | - | 128k | 102400 | DeepInfra (fp8) | 3 | 100 | Y | - |
| deepseek/deepseek-v4.1-flash | 0.050 | 0.200 | 0.080 | 0.001 | 1048k | 393216 | Baidu (fp8) | 33 | 99.9 | Y | opt |
| qwen/qwen3.5-9b | 0.076 | 0.112 | 0.083 | 0.040 | 262k | 65536 | Darkbloom (fp4) | 7 | 100 | Y | opt |
| deepseek/deepseek-v4-flash | 0.070 | 0.140 | 0.084 | 0.014 | 1048k | 131072 | Cohere (fp8) | 12 | 100 | Y | opt |
| openai/gpt-6-luna | 0.050 | 0.250 | 0.090 | 0.005 | 1050k | 128000 | OpenAI (unknown) | 6 | 100 | Y | opt |
| nvidia/nemotron-3-nano-30b-a3b | 0.060 | 0.240 | 0.096 | 0.012 | 262k | 235929 | Nebius (fp8) | 1 | 100 | Y | opt |
| qwen/qwen3.5-flash-02-23 | 0.065 | 0.260 | 0.104 | - | 1000k | 65536 | Alibaba (unknown) | 1 | 100 | N | opt |
| thinkingmachines/inkling-2-small | 0.075 | 0.250 | 0.110 | 0.015 | 1048k | 943718 | PrimeIntellect (fp4) | 9 | 99.7 | Y | mand |
| nvidia/nemotron-3-super-120b-a12b | 0.060 | 0.320 | 0.112 | - | 262k | 235929 | DeepInfra (bf16) | 3 | None | Y | opt |
| meta-llama/llama-4-scout | 0.080 | 0.240 | 0.112 | - | 327k | 294912 | DeepInfra (fp8) | 2 | 100 | Y | - |
| qwen/qwen3-coder-30b-a3b-instruct | 0.070 | 0.280 | 0.112 | - | 262k | 235929 | SiliconFlow (fp8) | 2 | 98.3 | Y | - |
| qwen/qwen3-32b | 0.080 | 0.280 | 0.120 | - | 40k | 16384 | DeepInfra (fp8) | 3 | 100 | Y | opt |
| z-ai/glm-4.7-flash | 0.061 | 0.400 | 0.128 | - | 131k | 117964 | Cloudflare (unknown) | 1 | 100 | Y | opt |
| qwen/qwen3-30b-a3b-instruct-2507 | 0.090 | 0.300 | 0.132 | - | 262k | 235929 | SiliconFlow (fp8) | 2 | 98.0 | Y | - |
| xiaomi/mimo-v2.6-flash | 0.100 | 0.277 | 0.135 | 0.003 | 65k | 58982 | Darkbloom (fp4) | 7 | 99.3 | Y | opt |
| google/gemma-4-31b-it | 0.096 | 0.296 | 0.136 | 0.010 | 131k | 65536 | Chutes (fp4) | 15 | 95.7 | Y | opt |
| qwen/qwen3.6-35b-a3b | 0.060 | 0.450 | 0.138 | 0.054 | 262k | 65536 | PrimeIntellect (fp8) | 9 | 99.9 | Y | opt |
| meta-llama/llama-3.3-70b-instruct | 0.100 | 0.320 | 0.144 | - | 131k | 16384 | DeepInfra (fp8) | 4 | 99.9 | Y | - |
| qwen/qwen3-235b-a22b-2507 | 0.072 | 0.440 | 0.146 | - | 262k | 235929 | DeepInfra (fp8) | 4 | 100 | Y | - |
| particle-ai/particle-1 | 0.070 | 0.500 | 0.156 | 0.030 | 1048k | 943718 | Particle AI (unknown) | 1 | 100 | Y | opt |
| bytedance-seed/seed-2.0-mini | 0.100 | 0.400 | 0.160 | - | 262k | 131072 | Seed (fp8) | 1 | 100 | N | opt |
| qwen/qwen3.8-flash | 0.113 | 0.382 | 0.167 | 0.014 | 1000k | 131072 | Alibaba (unknown) | 1 | 100 | N | opt |
| meta/muse-ember | 0.100 | 0.500 | 0.180 | 0.004 | 1048k | 524288 | Google (unknown) | 2 | 100 | Y | mand |
| anthropic/claude-haiku-5.5 | 0.100 | 0.500 | 0.180 | 0.010 | 1000k | 128000 | Google (unknown) | 5 | 100 | Y | opt |
| openai/gpt-5.6-luna | 0.100 | 0.600 | 0.200 | 0.010 | 1050k | 128000 | OpenAI (unknown) | 5 | 100 | Y | opt |
| mistralai/ministral-14b-2512 | 0.200 | 0.200 | 0.200 | 0.020 | 262k | 209715 | Mistral (unknown) | 1 | 99.7 | Y | - |
| qwen/qwen3.5-35b-a3b | 0.065 | 0.750 | 0.202 | 0.033 | 262k | 131072 | Darkbloom (fp4) | 5 | 99.5 | Y | opt |
| minimax/minimax-m3.1-flash | 0.131 | 0.525 | 0.210 | 0.013 | 1000k | 131072 | Venice (unknown) | 12 | 97.0 | Y | mand |
| tencent/hy3 | 0.132 | 0.528 | 0.211 | 0.033 | 262k | 128000 | Tencent (fp8) | 1 | 100 | N | opt |
| qwen/qwen3-next-80b-a3b-instruct | 0.072 | 0.880 | 0.234 | - | 262k | 235929 | DeepInfra (fp8) | 4 | 100 | Y | - |
| mistralai/mistral-small-2603 | 0.150 | 0.600 | 0.240 | 0.015 | 262k | 209715 | Mistral (unknown) | 1 | 100 | Y | opt |
| google/gemini-3.1-flash-lite | 0.125 | 0.750 | 0.250 | 0.012 | 1048k | 65536 | Google (unknown) | 6 | 79.7 | Y | opt |
| google/gemini-3.1-flash-lite-preview | 0.125 | 0.750 | 0.250 | 0.012 | 1048k | 65536 | Google AI Studio (unknown) | 3 | 100 | N | opt |
| qwen/qwen3-coder-next | 0.120 | 0.800 | 0.256 | 0.070 | 262k | 235929 | Parasail (bf16) | 1 | 100 | Y | - |
| qwen/qwen3.8-27b | 0.034 | 1.250 | 0.277 | 0.003 | 262k | 65536 | Chutes (fp8) | 24 | 90.2 | Y | opt |
| deepseek/deepseek-v3.2 | 0.260 | 0.380 | 0.284 | 0.130 | 163k | 147456 | DeepInfra (fp4) | 3 | 99.4 | Y | opt |
| z-ai/glm-4.5-air | 0.140 | 0.860 | 0.284 | - | 131k | 117964 | SiliconFlow (fp8) | 2 | 99.5 | N | opt |
| deepseek/deepseek-v3.2-exp | 0.270 | 0.410 | 0.298 | - | 163k | 147456 | SiliconFlow (fp8) | 1 | 99.4 | N | opt |
| openai/gpt-5-mini | 0.125 | 1.000 | 0.300 | 0.012 | 400k | 128000 | OpenAI (unknown) | 3 | 100 | Y | mand |
| z-ai/glm-5.3 | 0.070 | 1.320 | 0.320 | 0.070 | 1048k | 131072 | Relace (fp4) | 47 | 100 | Y | mand |
| deepseek/deepseek-chat | 0.256 | 0.712 | 0.347 | - | 163k | 147456 | DeepInfra (fp4) | 3 | 100 | Y | - |
| qwen/qwen3-coder-flash | 0.195 | 0.975 | 0.351 | 0.039 | 1000k | 65536 | Alibaba (unknown) | 1 | 100 | N | - |
| qwen/qwen3.7-plus | 0.221 | 0.881 | 0.353 | 0.045 | 1000k | 131072 | Alibaba (unknown) | 1 | 100 | N | opt |
| minimax/minimax-m3 | 0.224 | 0.880 | 0.355 | 0.045 | 524k | 131072 | DeepInfra (fp8) | 6 | 96.6 | Y | opt |
| qwen/qwen-plus | 0.260 | 0.780 | 0.364 | 0.052 | 1000k | 32768 | Alibaba (unknown) | 1 | 100 | N | - |
| google/gemini-3.5-flash-lite | 0.150 | 1.250 | 0.370 | 0.015 | 1048k | 65536 | Google (unknown) | 6 | 95.4 | Y | mand |
| qwen/qwen3.6-flash | 0.188 | 1.125 | 0.375 | - | 1000k | 65536 | Alibaba (unknown) | 1 | 100 | N | opt |
| deepseek/deepseek-v4-pro-0813 | 0.269 | 0.808 | 0.377 | 0.009 | 1048k | 393216 | Baidu (fp8) | 19 | 99.9 | Y | opt |
| stepfun/step-3.7-flash | 0.200 | 1.150 | 0.390 | 0.040 | 256k | 230400 | StepFun (fp8) | 1 | 100 | N | mand |
| deepseek/deepseek-chat-v3.1 | 0.250 | 0.950 | 0.390 | 0.130 | 163k | 147456 | DeepInfra (fp4) | 2 | 100 | Y | opt |
| mistralai/mistral-small-3.1-24b-instruct | 0.351 | 0.555 | 0.392 | - | 128k | 102400 | Cloudflare (unknown) | 1 | 100 | Y | - |
| reflection/beam-1.0-501b-a23b | 0.250 | 1.000 | 0.400 | 0.050 | 1048k | 131072 | Nebius (fp4) | 4 | 100 | Y | mand |
| deepseek/deepseek-chat-v3-0324 | 0.250 | 1.000 | 0.400 | - | 163k | 147456 | SiliconFlow (fp8) | 1 | 99.4 | N | - |
| deepseek/deepseek-v3.1-terminus | 0.270 | 1.000 | 0.416 | - | 163k | 147456 | SiliconFlow (fp8) | 1 | 98.1 | N | opt |
| inclusionai/ling-3.2-flash | 0.300 | 0.900 | 0.420 | 0.060 | 262k | 235929 | DeepInfra (bf16) | 1 | 100 | Y | opt |
| inclusionai/ling-3.1-flash | 0.300 | 0.900 | 0.420 | 0.060 | 1048k | 262144 | Ant Digital (fp8) | 1 | 91.8 | N | opt |
| z-ai/glm-4.6v | 0.300 | 0.900 | 0.420 | 0.050 | 131k | 32768 | Z.AI (fp8) | 1 | 99.9 | N | opt |
| mistralai/codestral-2508 | 0.300 | 0.900 | 0.420 | 0.030 | 256k | 204800 | Mistral (unknown) | 1 | 100 | Y | - |
| meta/muse-glimmer-30b | 0.250 | 1.100 | 0.420 | 0.030 | 131k | 117964 | ModelRun (bf16) | 4 | 100 | Y | mand |
| qwen/qwen3-coder | 0.300 | 1.000 | 0.440 | 0.100 | 262k | 65536 | DeepInfra (fp4) | 1 | 99.7 | Y | - |
| qwen/qwen3.5-27b | 0.180 | 1.500 | 0.444 | 0.018 | 262k | 235929 | Chutes (fp8) | 6 | 86.0 | Y | opt |
| xiaomi/mimo-v2.6-pro | 0.387 | 0.783 | 0.466 | 0.003 | 1048k | 943718 | DeepInfra (fp8) | 3 | 100 | Y | opt |
| motif-technologies/motif-3 | 0.300 | 1.200 | 0.480 | 0.060 | 262k | 235929 | KT (unknown) | 1 | 97.8 | N | opt |
| minimax/minimax-m2.5 | 0.300 | 1.200 | 0.480 | 0.060 | 65k | 58982 | DigitalOcean (unknown) | 1 | 100 | Y | mand |
| meta-llama/llama-4-maverick | 0.350 | 1.000 | 0.480 | 0.170 | 524k | 32768 | Parasail (fp8) | 1 | 100 | Y | - |
| radixark/daisyrose-27b | 0.150 | 1.875 | 0.495 | 0.037 | 262k | 235929 | DeepInfra (fp8) | 1 | 99.7 | Y | opt |
| google/gemini-3-flash-preview | 0.250 | 1.500 | 0.500 | 0.025 | 1048k | 65536 | Google (unknown) | 6 | 91.7 | Y | opt |
| qwen/qwen3.5-plus-02-15 | 0.260 | 1.560 | 0.520 | - | 1000k | 65536 | Alibaba (unknown) | 1 | 99.0 | N | opt |
| z-ai/glm-5.2 | 0.007 | 2.610 | 0.528 | 0.130 | 1048k | 131072 | Relace (fp4) | 25 | 100 | Y | opt |
| z-ai/glm-4.7 | 0.320 | 1.400 | 0.536 | 0.064 | 202k | 131072 | DeepInfra (fp4) | 3 | 100 | Y | opt |
| tencent/hy4 | 0.417 | 1.250 | 0.584 | 0.021 | 1048k | 65536 | Tencent (fp4) | 3 | 100 | Y | opt |
| inclusionai/ling-3.2-air | 0.500 | 1.000 | 0.600 | 0.050 | 262k | 32768 | Featherless (fp8) | 1 | 100 | Y | opt |
| xiaomi/mimo-v2.6-flash-mopd | 0.500 | 1.000 | 0.600 | 0.050 | 1048k | 32768 | Featherless (fp8) | 1 | 100 | Y | opt |
| thinkingmachines/inkling-small | 0.450 | 1.200 | 0.600 | 0.100 | 524k | 262144 | DeepInfra (fp4) | 1 | 99.9 | Y | opt |
| nvidia/nemotron-3-ultra-550b-a55b | 0.250 | 2.000 | 0.600 | 0.100 | 262k | 235929 | KT (unknown) | 6 | 99.5 | Y | opt |
| qwen/qwen3.5-plus-20260420 | 0.300 | 1.800 | 0.600 | - | 1000k | 65536 | Alibaba (unknown) | 1 | 100 | N | opt |
| bytedance-seed/seed-2.0-lite | 0.250 | 2.000 | 0.600 | - | 262k | 131072 | Seed (fp8) | 1 | 100 | N | opt |
| qwen/qwen3.5-122b-a10b | 0.260 | 2.080 | 0.624 | - | 262k | 65536 | Alibaba (unknown) | 1 | 100 | N | opt |
| z-ai/glm-4.6 | 0.400 | 1.600 | 0.640 | 0.080 | 202k | 131072 | DeepInfra (fp4) | 3 | 100 | Y | opt |
| qwen/qwen3.6-plus | 0.325 | 1.950 | 0.650 | - | 1000k | 65536 | Alibaba (unknown) | 1 | 100 | N | opt |
| google/gemini-3.8-flash | 0.375 | 1.875 | 0.675 | 0.037 | 1048k | 65536 | Google AI Studio (unknown) | 6 | 97.2 | Y | mand |
| google/gemini-3.7-flash | 0.375 | 1.875 | 0.675 | 0.037 | 1048k | 65536 | Google (unknown) | 6 | 55.7 | Y | mand |
| google/gemini-3.6-flash | 0.375 | 1.875 | 0.675 | 0.037 | 1048k | 65536 | Google (unknown) | 6 | 98.8 | Y | mand |
| qwen/qwen3.6-27b | 0.250 | 2.430 | 0.686 | 0.025 | 262k | 65536 | Chutes (fp8) | 7 | 99.4 | Y | opt |
| mistralai/mistral-large-2512 | 0.500 | 1.500 | 0.700 | 0.050 | 262k | 209715 | Mistral (unknown) | 1 | 99.4 | Y | - |
| meta-llama/llama-3.1-70b-instruct | 0.720 | 0.720 | 0.720 | - | 131k | 8192 | Amazon Bedrock (unknown) | 1 | 100 | Y | - |
| qwen/qwen3.5-397b-a17b | 0.360 | 2.400 | 0.768 | 0.176 | 262k | 81920 | DeepInfra (fp8) | 5 | 100 | Y | opt |
| deepseek/deepseek-r1-0528 | 0.500 | 2.180 | 0.836 | - | 163k | 147456 | SiliconFlow (fp8) | 1 | 99.2 | N | mand |
| minimax/minimax-m2.7 | 0.600 | 1.800 | 0.840 | - | 196k | 131072 | Groq (unknown) | 1 | 100 | Y | mand |
| z-ai/glm-4.5v | 0.600 | 1.800 | 0.840 | 0.110 | 65k | 16384 | Z.AI (fp8) | 1 | 100 | N | opt |
| z-ai/glm-5 | 0.600 | 1.920 | 0.864 | 0.120 | 198k | 128000 | StreamLake (fp8) | 5 | 100 | Y | opt |
| moonshotai/kimi-k2.6 | 0.540 | 2.280 | 0.888 | 0.054 | 262k | 65535 | Chutes (int4) | 10 | 99.3 | Y | opt |
| openai/gpt-6.1-terra | 0.500 | 2.500 | 0.900 | 0.025 | 1050k | 128000 | OpenAI (unknown) | 5 | 100 | Y | opt |
| bytedance-seed/seed-2-1-turbo | 0.500 | 2.500 | 0.900 | - | 262k | 235929 | Seed (fp8) | 1 | 100 | N | opt |
| moonshotai/kimi-k2.5 | 0.500 | 2.500 | 0.900 | 0.150 | 262k | 235929 | SiliconFlow (int4) | 2 | 98.8 | Y | opt |
| z-ai/glm-4.5 | 0.600 | 2.200 | 0.920 | 0.110 | 131k | 98304 | Z.AI (fp8) | 1 | 100 | N | opt |
| mistralai/mistral-large-4-0 | 0.700 | 2.100 | 0.980 | 0.070 | 1048k | 262144 | Mistral (unknown) | 1 | 99.7 | Y | opt |
| deepseek/deepseek-v4-pro | 0.879 | 1.507 | 1.005 | 0.200 | 1048k | 393216 | Relace (fp4) | 9 | 100 | Y | opt |
| moonshotai/kimi-k2.7-code | 0.600 | 3.000 | 1.080 | 0.120 | 262k | 235929 | CoreWeave (int4) | 6 | 100 | Y | mand |
| tencent/hy4-preview | 0.834 | 2.501 | 1.167 | 0.042 | 1048k | 262144 | SiliconFlow (fp8) | 1 | 99.4 | N | opt |
| z-ai/glm-5.1 | 0.850 | 2.750 | 1.230 | 0.085 | 202k | 65535 | Chutes (fp8) | 6 | 98.8 | N | opt |
| minimax/minimax-m4 | 0.800 | 3.100 | 1.260 | 0.050 | 1000k | 524288 | Minimax (unknown) | 1 | 100 | N | mand |
| stepfun/step-5 | 1.000 | 2.700 | 1.340 | 0.100 | 1048k | 943718 | Together (unknown) | 2 | 99.9 | Y | mand |
| google/gemini-4-hydrogen | 0.750 | 3.750 | 1.350 | 0.037 | 1048k | 943718 | Google AI Studio (unknown) | 5 | 97.1 | Y | mand |
| google/gemini-3.5-flash | 0.750 | 4.500 | 1.500 | 0.075 | 1048k | 65536 | Google (unknown) | 6 | 48 | Y | mand |
| x-ai/grok-4.3 | 1.250 | 2.500 | 1.500 | 0.200 | 1000k | 900000 | xAI (unknown) | 4 | 100 | Y | opt |
| x-ai/grok-4.20 | 1.250 | 2.500 | 1.500 | 0.200 | 2000k | 1800000 | xAI (unknown) | 4 | 100 | Y | opt |
| openai/gpt-5.1 | 0.625 | 5.000 | 1.500 | 0.062 | 400k | 128000 | OpenAI (unknown) | 4 | 100 | Y | opt |
| thinkingmachines/inkling | 1.000 | 4.050 | 1.610 | 0.170 | 524k | 471859 | Together (unknown) | 3 | 99.3 | Y | opt |
| z-ai/glm-5.4 | 1.200 | 4.000 | 1.760 | 0.220 | 1048k | 131072 | PrimeIntellect (unknown) | 9 | 98.1 | Y | mand |
| z-ai/glm-5v-turbo | 1.200 | 4.000 | 1.760 | 0.240 | 202k | 131072 | Z.AI (fp8) | 1 | 99.5 | N | opt |
| z-ai/glm-5-turbo | 1.200 | 4.000 | 1.760 | 0.240 | 202k | 131072 | Z.AI (unknown) | 1 | 100 | N | opt |
| moonshotai/kimi-k3.1-pro | 0.253 | 8.100 | 1.822 | 0.180 | 1048k | 943718 | Wafer (mxfp4) | 35 | 98.8 | Y | opt |
| meta/muse-spark-open | 1.250 | 4.250 | 1.850 | 0.150 | 1000k | 262144 | Modal (unknown) | 5 | 99.8 | Y | mand |
| meta/muse-spark-1.3 | 1.250 | 4.250 | 1.850 | 0.150 | 1048k | 943718 | Google (unknown) | 2 | 99.7 | Y | mand |
| meta/muse-spark-1.2 | 1.250 | 4.250 | 1.850 | 0.150 | 1048k | 943718 | Meta (unknown) | 1 | 100 | N | mand |
| meta/muse-spark-1.1 | 1.250 | 4.250 | 1.850 | 0.150 | 1048k | 943718 | Meta (unknown) | 1 | 100 | N | mand |
| qwen/qwen4-max | 1.425 | 4.275 | 1.995 | 0.071 | 1000k | 131072 | Alibaba (unknown) | 1 | 100 | N | opt |
| qwen/qwen3.7-max | 1.475 | 4.425 | 2.065 | 0.295 | 1000k | 131072 | Alibaba (unknown) | 1 | 100 | N | opt |
| moonshotai/kimi-k3 | 0.276 | 9.600 | 2.141 | 0.130 | 1048k | 943718 | Wafer (mxfp4) | 27 | 100 | Y | opt |
| z-ai/glm-5.3-prime | 1.680 | 5.280 | 2.400 | 0.336 | 1000k | 131072 | Alibaba (unknown) | 1 | 100 | N | mand |
| mistralai/mistral-medium-3-5 | 1.500 | 7.500 | 2.700 | - | 262k | 209715 | Mistral (unknown) | 1 | 99.5 | Y | opt |
| x-ai/grok-4.7 | 2.000 | 6.000 | 2.800 | 0.500 | 500k | 450000 | Amazon Bedrock (unknown) | 5 | 91.5 | Y | mand |
| qwen/qwen3.8-max-0902 | 2.000 | 6.000 | 2.800 | 0.250 | 1000k | 131072 | Alibaba (unknown) | 2 | 100 | N | mand |
| qwen/qwen3.8-2.4t-a95b | 2.000 | 6.000 | 2.800 | 0.250 | 1000k | 900000 | Fireworks (unknown) | 2 | 98.8 | Y | mand |
| x-ai/grok-4.6 | 2.000 | 6.000 | 2.800 | 0.500 | 500k | 450000 | xAI (unknown) | 4 | 99.9 | Y | mand |
| x-ai/grok-4.5 | 2.000 | 6.000 | 2.800 | 0.300 | 500k | 450000 | xAI (unknown) | 4 | 100 | Y | mand |
| openai/gpt-5 | 1.250 | 10.000 | 3.000 | 0.125 | 400k | 128000 | Azure (unknown) | 2 | 100 | Y | mand |
| google/gemini-2.5-pro-preview | - | - | 3.000 | | 1048576 | | no endpoints | 0 | | | |
| anthropic/claude-sonnet-5.5 | 2.000 | 10.000 | 3.600 | 0.100 | 1000k | 128000 | Google (unknown) | 5 | 100 | Y | mand |

## Candidates (28)

Family groups evidence work. Blend = 4:1 in:out per M at cheapest tool-capable endpoint. Sonnet 5.5 = 3.600.

| id | family | free | blend | vs Sonnet | why |
|---|---|---|---|---|---|
| recursive/flint-v1.1:free | flint | Y | 0.000 | 0% | open-weight MoE 39.8B/2.5B active, built for coding agents [S]; free, 262k, bf16 single provider |
| particle-ai/particle-1:free | particle | Y | 0.000 | 0% | post-trained on DeepSeek V4.1 Flash for agentic coding [S]; free twin of paid particle-1 |
| nvidia/nemotron-3-ultra-550b-a55b:free | nemotron | Y | 0.000 | 0% | 550B/55B-active open model, free, 1M ctx; uptime 90% [M]; max out 64k |
| google/gemma-4-31b-it:free | gemma | Y | 0.000 | 0% | free 31B dense, max out only 32k; weak-coder control |
| particle-ai/particle-1 | particle | N | 0.156 | 4% | token-efficient agentic coding on DeepSeek V4.1 Flash [S]; paid, ZDR, cache 0.03 |
| qwen/qwen3-coder-30b-a3b-instruct | qwen3-coder | N | 0.112 | 3% | small coder; same weights class as local qwen3-coder:30b so direct local-vs-cloud comparison |
| qwen/qwen3-coder-next | qwen3-coder | N | 0.256 | 7% | next-gen coder; single provider Parasail bf16; cache 0.07 |
| qwen/qwen3-coder | qwen3-coder | N | 0.440 | 12% | 480B/35B coder, agentic tuned [S]; 1 provider DeepInfra fp4; cache 0.10 |
| qwen/qwen3.6-35b-a3b | qwen3 | N | 0.138 | 4% | 35B/3B MoE generalist; local twin exists (qwen3.6 27b/coding benched) |
| qwen/qwen3.8-27b | qwen3 | N | 0.277 | 8% | 27B dense, 24 providers, in 0.034 out 1.25; fp8 Chutes |
| deepseek/deepseek-v4.1-flash | deepseek-v4 | N | 0.080 | 2% | cheapest strong generalist: 0.05/0.20, 33 providers, cache 0.001, 1M ctx |
| deepseek/deepseek-v4-pro-0813 | deepseek-v4 | N | 0.377 | 10% | GA V4 Pro, 0.27/0.81 Baidu fp8, 19 providers; cheap frontier-class |
| deepseek/deepseek-v3.2 | deepseek-v3 | N | 0.284 | 8% | proven agentic baseline, 0.26/0.38, cache 0.13 |
| moonshotai/kimi-k2.7-code | kimi | N | 1.080 | 30% | coding-focused Kimi [S]; 0.60/3.00, 6 providers, int4 CoreWeave |
| moonshotai/kimi-k2.6 | kimi | N | 0.888 | 25% | 0.54/2.28 Chutes int4; prior-gen Kimi for price/quality ladder |
| z-ai/glm-5.3 | glm | N | 0.320 | 9% | long-horizon SWE/agent model [S]; 0.07/1.32, 47 providers, 1M ctx |
| z-ai/glm-5.3-flash | glm | N | 0.048 | 1% | 0.04/0.078, 38 providers; cheapest GLM, reasoning mandatory |
| z-ai/glm-5.2 | glm | N | 0.528 | 15% | in 0.007 out 2.61 (cache-heavy agent loops cheap on input), 25 providers |
| minimax/minimax-m3 | minimax | N | 0.355 | 10% | long-horizon agentic coding [S]; 0.22/0.88 DeepInfra fp8; mand reasoning absent (opt) |
| mistralai/codestral-2508 | mistral | N | 0.420 | 12% | coding-tuned FIM/code model; 0.30/0.90; no reasoning; expires 2026-12-31 (exp field) [M] |
| openai/gpt-oss-120b | gpt-oss | N | 0.054 | 1% | open weights 117B/5B-active; 0.03/0.15, 17 providers, ZDR; 131k ctx |
| openai/gpt-6-luna | gpt-luna | N | 0.090 | 2% | OpenAI small tier 0.05/0.25, cache 0.005, 1.05M ctx, ZDR |
| google/gemini-3.6-flash | gemini-flash | N | 0.675 | 19% | coding/agentic flash [S]; 0.375/1.875, cache 0.037, 6 providers |
| google/gemini-3.1-flash-lite | gemini-flash | N | 0.250 | 7% | 0.125/0.75; uptime 79.7% 1d [M] on cheapest endpoint |
| xiaomi/mimo-v2.6-pro | mimo | N | 0.466 | 13% | 1T+ flagship [S]; 0.39/0.78 DeepInfra fp8, cache 0.003 |
| stepfun/step-3.7-flash | stepfun | N | 0.390 | 11% | 0.20/1.15, single provider, no ZDR |
| x-ai/grok-4.3 | grok | N | 1.500 | 42% | no grok-code model in catalog [M]; 1.25/2.50 is the nearest xAI option, ZDR |
| anthropic/claude-sonnet-5.5 | claude | N | 3.600 | 100% | REFERENCE baseline $2/$10 blended 3.60, cache 0.10 |
| anthropic/claude-haiku-5.5 | claude | N | 0.180 | 5% | REFERENCE $0.10/$0.50 blended 0.18, cache 0.01 |

Caveats
- Cheapest endpoint is often int4/fp4 (Darkbloom, Relace, Chutes); pin provider + quant in tests, quality may differ from first-party.
- Data policy: endpoints API exposes no training/retention fields [M]. Only /endpoints/zdr list used. Free models: assume prompts may be logged/trained [U]; no company code on :free.
- Dropped: stealth/tinsel-alpha (expires today), openai/gpt-5-mini and gpt-5-nano (expire 2026-12-11), openrouter/free (router, no fixed model), :batch (not interactive).
- No devstral or grok-code model in the 2026-12-08 catalog [M].
- Sonnet 5.5 price [M]: $2 in / $10 out / $0.10 cache read per M, https://openrouter.ai/api/v1/models
