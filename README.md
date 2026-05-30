# 🏁 AWS DeepRacer Reinforcement Learning Model Analysis

A reinforcement learning case study analysing an AWS DeepRacer model using exported model metadata, reward-function design, hyperparameters, checkpoint performance, training metrics, telemetry data, and evaluation evidence.

This project is not just a model upload. It is an analysis of how the model was configured, how it behaved during training, what the reward function encouraged, and why checkpoint selection should be based on evaluation evidence rather than assuming the latest checkpoint is the best.

## 🏎️ Evaluation Video

The video below shows an evaluation run from the analysed AWS DeepRacer model.

![iteration_34_evaluation_preview.gif](assets/iteration_34_evaluation_preview.gif)

🎥 [Watch full evaluation video](videos/iteration_34_evaluation_camera_45degree.mp4))

---

# 🏆 AWS DeepRacer Achievements

This project is connected to my AWS DeepRacer experimentation and competition activity.

Achievements represented:

* First Race badge - Winner of AWS Cloud Fringe DeepRacer Event
* Top 35 in Europe - AWS DeepRacer League 
* Top 10% — United Kingdom
* AWS DeepRacer participation and experimentation milestones

![deepracer_badges.png](assets/deepracer_badges.png)

---

# Project overview

AWS DeepRacer is a reinforcement learning environment where a model learns to drive around a simulated track by receiving rewards for desirable behaviour.

This project analyses a trained AWS DeepRacer model using:

* model metadata
* reward-function logic
* hyperparameters
* checkpoint results
* training metrics
* iteration telemetry
* generated charts
* evaluation video evidence

The goal is to understand the model as an engineering system: its inputs, action space, reward incentives, training behaviour, checkpoint performance, and improvement opportunities.

---

# Why this project exists

Reinforcement learning models are highly sensitive to feedback loops.

A model can appear to improve during training while still developing unstable behaviour, overfitting to certain track conditions, or performing worse in later checkpoints.

This project explores questions such as:

* What behaviour did the reward function encourage?
* Which checkpoint performed best?
* Did the model improve consistently over time?
* How stable was the car during evaluation?
* What do reward, progress, throttle, and off-track behaviour tell us?
* What would I improve in the next training iteration?

This turns the DeepRacer model into a practical case study in experimentation, model evaluation, and evidence-based engineering.

--- 

# 🔬 Key findings

* The model used `clipped_ppo`, a common reinforcement learning algorithm used in AWS DeepRacer.
* The action space was continuous, allowing a wider range of steering and speed choices than a fixed discrete action space.
* The model used both `FRONT_FACING_CAMERA` and `SECTOR_LIDAR`, giving it visual track input and obstacle-awareness capability.
* The neural network was a shallow deep convolutional network with greyscale preprocessing.
* The configured speed range was `0.8` to `4.0`.
* The configured steering range was `-30°` to `30°`.
* The best-performing checkpoint was not the final checkpoint.
* Checkpoint `28_Step-158218.ckpt` achieved an average evaluation metric of `100`.
* The later checkpoint `34_Step-217496.ckpt` achieved a lower average evaluation metric of approximately `67.18`.
* This shows why reinforcement learning model selection should be based on evaluation results, not simply the latest training output.
* 
---

# Model configuration

| Area               | Configuration                      |
|--------------------|------------------------------------|
| Training algorithm | `clipped_ppo `                     |
| Action space type  | Continuous                         |
| Sensors            | Front-facing camera, sector LiDAR  |
| Neural network     | Deep convolutional network shallow |
| Preprocessing      | Greyscale                          |
| Speed range        | `0.8 to 4.0 `                      |
| Steering range     | `-30° to 30°  `                    |
| Model version      | ` 5`                               |


The combination of front-facing camera and sector LiDAR gave the model both visual track awareness and obstacle-distance information. The continuous action space allowed more granular control, but also increased the importance of careful reward shaping.

---

# 🧠 Reward function strategy

The reward function was designed to balance several behaviours:

* staying near the centre line
* keeping all wheels on track
* penalising sharp steering
* penalising off-track behaviour
* encouraging controlled speed
* rewarding progress
* maintaining safe distance from obstacles

The reward function includes logic for:

* track_width
* distance_from_center
* all_wheels_on_track
* speed
* steering_angle
* progress
* is_offtrack
* closest_objects

The core design encourages the car to remain stable and make progress while avoiding excessive steering and off-track behaviour.

---

# Reward design summary

| **Behaviour**        | **Reward strategy**                                            |
|----------------------|----------------------------------------------------------------|
| Centre-line tracking | Higher reward when closer to the centre                        |
| Off-track behaviour  | Strong penalty                                                 |
| Sharp steering       | Reward multiplier reduction                                    |
| Speed on straights   | Additional reward when steering is low                         |
| Speed in corners     | Smaller reward when steering is higher and speed is controlled |
| Obstacle distance    | Additional reward when objects are safely distant              |
| Progress             | Incremental reward based on completion progress                |


## Reward-function trade-off

The function rewards progress heavily, which can help the model learn movement around the track. However, if progress reward dominates too much, the model may learn aggressive behaviour that increases off-track risk.

A future version could improve this by making speed rewards more context-aware, especially around corners, track width, and steering stability.

--- 

# 🏁 Checkpoint comparison

One of the most important findings in this project is that the best checkpoint was not the final checkpoint.

| Checkpoint            | Step    | Average evaluation metric | Notes           |
|-----------------------|---------|---------------------------|-----------------|
| `28_Step-158218.ckpt` | 158,218 | `100`                     | Best checkpoint |
| `34_Step-217496.ckpt` | 217,496 | `67.18 `                  | Last checkpoint |


This is an important reinforcement learning lesson:

`The latest checkpoint is not always the best checkpoint.`

Model selection should be based on evaluation evidence, not training recency.

---

# 📈 Training and telemetry analysis

The analysis uses two main data sources:

| File                            | Purpose                                |
|---------------------------------|----------------------------------------|
| data/training_metrics.json      | Episode-level training metrics         |
| data/iteration_34_telemetry.csv | Step-level telemetry from iteration 34 |


The training metrics include:

* episode number
* reward score
* completion percentage
* elapsed time
* episode status

The telemetry data includes:

* step number
* X/Y position
* yaw
* steering
* throttle
* reward
* progress
* episode status
* wheels-on-track state

Together, these files allow the model to be analysed from both a training-performance and driving-behaviour perspective.

---

# 📈 Generated charts

## The charts below are generated by:

`python analysis/generate_charts.py`

### Reward score over training episodes

This chart shows how reward changed across training episodes.

![reward_score_trend.png](assets/reward_score_trend.png)
---

### Completion percentage over training episodes

This chart shows how much of the track the model completed during training episodes.

![completion_percentage_trend.png](assets/completion_percentage_trend.png)


### Episode status distribution

This chart shows the distribution of training outcomes, including off-track or completed episodes.

![episode_status_distribution.png](assets/episode_status_distribution.png)


### Throttle distribution

This chart shows how throttle values were distributed in the iteration 34 telemetry.

![throttle_distribution.png](assets/throttle_distribution.png)

---

# How to reproduce the analysis

1. Clone the repository
`git clone 
cd aws-deepracer-rl-model-analysis`

2. Create a virtual environment
`python -m venv .venv`

Activate it on Windows PowerShell:

`.\.venv\Scripts\Activate.ps1`

Activate it on macOS or Linux:

`source .venv/bin/activate`

3. Install dependencies
`pip install -r requirements.txt`

4. Validate dependencies
`python -c "import pandas, matplotlib, numpy; print('analysis dependencies installed successfully')"
`
Expected output:

`analysis dependencies installed successfully`

5. Generate charts
`python analysis/generate_charts.py`

**Expected output:**

Charts generated successfully in assets/

Training episodes analysed: ...

Telemetry rows analysed: ...

Best checkpoint: 28_Step-158218.ckpt

Last checkpoint: 34_Step-217496.ckpt

---

**The generated charts are written into:**

**assets/**

--- 

# Technology stack

* AWS DeepRacer
* Reinforcement learning
* Proximal Policy Optimisation / clipped PPO
* Python
* Pandas
* Matplotlib
* JSON
* CSV telemetry analysis
* Model checkpoint analysis

---

# Security and sanitisation notes

Raw AWS DeepRacer logs can contain sensitive or account-specific information, including:

* AWS account IDs
* S3 bucket paths
* ARNs
* KMS key references
* Kinesis stream names
* training job identifiers
* internal model artifact paths

For that reason, this repository focuses on:

* sanitized model metadata
* reward function logic
* hyperparameters
* checkpoint summary
* training metrics
* telemetry data
* generated charts
* evaluation video

Raw logs and large binary model artifacts are excluded from the public repository.

---

# 💡 Lessons learned

This project reinforced several engineering lessons:

1. **The latest model is not always the best model**

The best checkpoint achieved a stronger evaluation result than a later checkpoint. This shows why model selection should be evidence-based.

2. **Reward design shapes behaviour**

The model learns what the reward function incentivises. If the reward function overemphasises progress, the car may learn aggressive behaviours that need to be balanced with stability and track control.

3. **Telemetry gives better insight than headline metrics alone**

Reward score and completion percentage are useful, but step-level telemetry gives deeper insight into throttle, steering, progress, and failure patterns.

4. **Reinforcement learning requires iteration**

A good DeepRacer model is not created by one training run. It requires reward tuning, checkpoint comparison, evaluation, and repeated analysis.

5. **Model evaluation is an operational decision**

Choosing a checkpoint is similar to choosing a production release: the decision should be based on evidence, stability, and performance rather than recency.

---

# 👤Author

Built by Alex 🚀 as an AWS DeepRacer reinforcement learning analysis project.

This project reflects my interest in AWS, experimentation, data-driven engineering, model evaluation, and systems thinking.