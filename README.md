<h1 align="center">Bengali Outbound Real Estate Site Visit Scheduling Agent</h1>

<p align="center">
  <a href="https://www.youtube.com/watch?v=PsHZ_9urK0U">
    <img src="assets/demo.gif" alt="Watch the demo call on YouTube" width="600">
  </a>
</p>

<p align="center"><em>Click the image to watch the demo call on YouTube.</em></p>

A Bengali voice AI agent that makes outbound pre-sales calls for a real estate company. It calls potential buyers, tells them about a property and checks whether they are interested. If they are, it asks for a preferred date and time for a site visit. This lets the sales team focus on interested buyers instead of calling every contact themselves.

## Tech Stack

- **Language:** Python
- **Telephony Framework:** LiveKit
- **Frontend:** [LiveKit Agent Starter React](https://github.com/livekit-examples/agent-starter-react)
- **Agent Deployment:** LiveKit Cloud (Free Tier)
- **AI Models:**

<img src="assets/model_usage.png" alt="Speech-to-Text, LLM and Text-to-Speech models used" width="600">

## Conversation Flow Diagram

<p align="center">
  <img src="assets/bijazen_conversation_flow_diagram.png" alt="Conversation flow diagram" width="800">
</p>

## Cost Breakdown

**AI model cost breakdown for the demo call**

### LLM

![LLM token usage](assets/llm_token_usage.png)

**Groq gpt-oss-20b**

- $0.17 per 1M input tokens
- $0.36 per 1M output tokens

```
Input:   3,100 / 1,000,000 × $0.17 = $0.000527
Output:    286 / 1,000,000 × $0.36 = $0.000103
LLM cost                           = $0.000630
```

### Speech

![Speech usage](assets/speech_usage.png)

**Speech-to-text, Speechmatics Linden-1:** $0.30 per hour

```
STT cost = 57 sec / 3,600 × $0.30 = $0.004750
```

**Text-to-speech, Cartesia Sonic 3:** $50 per 1M characters

```
TTS cost = 541 / 1,000,000 × $50 = $0.027050
```

### Total

```
$0.000630 (LLM) + $0.004750 (STT) + $0.027050 (TTS) = $0.032430
```

**In BDT:** $0.032430 × 124.77 = **BDT 4.05**

## Call Scenarios

<div align="center">

| Scenario                 |                                                                 Demo                                                                 |
| ------------------------ | :----------------------------------------------------------------------------------------------------------------------------------: |
| User is away             |       <a href="https://www.youtube.com/watch?v=RHX5SjRKnfI"><img src="assets/demo.gif" alt="User is away demo" width="80"></a>       |
| Negative acknowledgement | <a href="https://www.youtube.com/watch?v=I2i2w8cxeuc"><img src="assets/demo.gif" alt="Negative acknowledgement demo" width="80"></a> |
| Irrelevant user response | <a href="https://www.youtube.com/watch?v=0_hptLdvco0"><img src="assets/demo.gif" alt="Irrelevant user response demo" width="80"></a> |

</div>

## Installation & Setup

**Step 1: Clone the repository**

Clone the repository and navigate to the project directory.

```bash
git clone https://github.com/Neloy-Barman/Bengali_Outbound_Real_Estate_Site_Visit_Scheduling_Agent.git
cd Bengali_Outbound_Real_Estate_Site_Visit_Scheduling_Agent
```

**Step 2: Create a Python virtual environment**

```bash
python -m venv venv
```

Activate the virtual environment:

```bash
venv\Scripts\activate
```

**Step 3: Install Python dependencies**

```bash
pip install -r requirements.txt
```

**Step 4: Install LiveKit CLI**

Install the LiveKit CLI using Windows Package Manager:

```bash
winget upgrade LiveKit.LiveKitCLI
```

Verify the installation:

```bash
lk --version
```

**Step 5: Authenticate with LiveKit Cloud**

Authenticate your CLI with your LiveKit Cloud account:

```bash
lk cloud auth
```

Sign in through the browser and select your LiveKit project.

**Step 6: Configure environment variables**

Create your environment configuration file from the provided example:

```bash
cp .env.example .env
```

Open `.env` and add the required API keys and credentials for LiveKit, Speechmatics, Cartesia, and Groq.

Once configured, create `.env.local` for running the agent locally:

```bash
cp .env .env.local
```

**Step 7: Test the agent locally (Optional)**

If you want to test the agent locally before deploying it, run:

```bash
lk agent console
```

This starts the agent in the console and allows you to interact with it using your microphone.

**Step 8: Deploy the agent to LiveKit Cloud**

Deploy your agent using the LiveKit CLI:

```bash
lk agent create --ignore-empty-secrets
```

Follow the prompts to complete the deployment.

**Step 9: Verify Node.js and npm installation**

Check whether Node.js and npm are installed:

```bash
node -v
npm -v
```

**Step 10: Install pnpm**

Install pnpm globally:

```bash
npm install -g pnpm
```

Verify the installation:

```bash
pnpm -v
```

**Step 11: Install frontend dependencies**

Navigate to the frontend directory:

```bash
cd frontend
```

Install the required dependencies:

```bash
pnpm install
```

**Step 12: Start the LiveKit agent**

Start the deployed agent:

```bash
lk agent start
```

**Step 13: Start the frontend**

Start the development server:

```bash
pnpm dev
```

**Step 14: Access the application**

Open the following URL in your browser:

[http://localhost:3000/](http://localhost:3000/)

You can now interact with the frontend and start talking to your deployed voice AI agent.

## Design Decisions FAQ

<details>
<summary><b>Why an STT → LLM → TTS ("sandwich") pipeline?</b></summary>

It is controllable and reliable. We define what happens at each stage and can route each result down a different path as needed.

</details>

<details>
<summary><b>Why not a speech-to-speech (realtime) model?</b></summary>

Speech-to-speech models listen, reason and reply in one step, which lowers latency. The trade-offs for this use case are:

- **Less control:** it is harder to hold the model to a fixed script.
- **Drift:** as turns accumulate, the model can hallucinate or wander off the defined path.
- **Cost:** these models are typically more expensive to run.

</details>

<details>
<summary><b>Why not an autonomous AI agent with tool calling?</b></summary>

This is an outbound call with a clear, fixed flow: we know what to ask and what to collect. An agent that decides its own steps and calls tools would spend extra tokens and time without adding anything the call needs.

</details>

<details>
<summary><b>Why LiveKit agents instead of a LangGraph state graph?</b></summary>

LiveKit is already the telephony framework here, and its `Agent` class covers what stage control needs: speaking, handing over to another agent and shutting down the session. Using it directly avoids adding a second framework for a flow this linear.

</details>

<details>
<summary><b>Why classify user intent at every stage?</b></summary>

Phone calls are short, and the user can hang up at any moment. Each reply mainly has to answer one question: should we move forward? The first stage distinguishes four intents (positive, negative, not interested and others). Later stages check for a positive or negative reply, and extract the date or time where needed.

</details>

<details>
<summary><b>Why a short LLM call per stage instead of sending the conversation history?</b></summary>

Latency matters a great deal on a phone call. Each call sends only the stage's system prompt, the agent's question and the user's reply. A small input keeps the response fast and keeps the model focused on one task.

</details>

<details>
<summary><b>Why doesn't the agent keep track of previous turns?</b></summary>

The goal is narrow: check whether the customer is interested and, if so, collect a preferred date and time for a visit. The flow only moves forward, so each decision depends on the latest question and answer.

**Trade-off:** a user who wants to go back and change an earlier answer is not handled by this design.

</details>

<details>
<summary><b>Can the replies be more natural than pre-defined lines?</b></summary>

Yes. The LLM can be asked to write the next question in context while it classifies the reply, with an extra field for that text in the response schema.

**Trade-off:** replies would sound more natural, but we would have less control over what is said, and generation would take longer.

</details>

<details>
<summary><b>The voice sounds robotic. How can it be improved?</b></summary>

The current version uses a text-to-speech (TTS) model on free credits, so it is not the most natural option available. Other TTS providers, including paid ones, offer better voices and controls for emotion. Any replacement should be tested by ear in Bengali.

</details>
