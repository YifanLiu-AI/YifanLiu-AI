# Yifan Liu

[Website](https://yifanliu-ai.github.io/) · [Email](mailto:yifanliu.ai@gmail.com) · [GitHub profile](https://github.com/YifanLiu-AI)

## About

I'm a mechanical engineering undergraduate at **South China University of Technology** (Class of 2028). I work on **robot manipulation**. I'm interested in how agents can use vision-language-action models as tools to control robots.

I'm looking for PhD or MPhil opportunities in robotics.

## Research and internship experience

**Shanghai Jiao Tong University**<br>
<sub>DengLab · Research intern · Oct 2026</sub><br>
Mentored by [Zhijie Deng](https://thudzj.github.io/)<br>
Collaborated with [Jianbo](https://github.com/88runaway)

**South China University of Technology**<br>
<sub>MIAA Lab · Research intern · Nov 2025–May 2026</sub><br>
Mentored by [Huiping Zhuang](https://www2.scut.edu.cn/wusie_en/2022/0712/c25923a490131/page.htm)<br>
Collaborated with [Zepeng](https://oplisty.github.io/) and [Yinuo](https://innovationasuna.github.io/)

**Shenzhen Loop Area Institute**<br>
<sub>RAPID Lab · Research intern · Jun–Sep 2026</sub><br>
Mentored by [Hui Cheng](https://www.slai.edu.cn/en/teacher/530)<br>
Collaborated with [Haitao](https://github.com/Robojiang)

**The Hong Kong Polytechnic University**<br>
Mentored by [Wentao Zhu](https://wentao.live/)<br>
Collaborated with [Chengtai](https://wozhendetainanle.github.io/) and [Yangyi](https://yangyi-guo.github.io/)

## Selected research projects

### SLA-TriMix

**NeurIPS 2026 Workshop** · Oral presentation<br>
<sub>December 2026 · Team MIAA-HCC</sub>

Yinuo Ge, **Yifan Liu**, Wei Shan, Zepeng Lin, Muyang Li, Qichao Zhao, Cen Chen, Huiping Zhuang

[Report](https://arxiv.org/abs/2612.14281) · [NeurIPS program](https://nips.cc/virtual/2026/181226) · [Code](https://github.com/innovationasuna/SLA-TriMix)

We used 565 real demonstrations to guide the generation of 9,000 synthetic trajectories across ten bimanual tasks. Our three-stage training schedule combined synthetic training, real-world adaptation and task-specific fine-tuning.

### RoboSyn Challenge

**NeurIPS 2026** · 3rd worldwide<br>
<sub>August–October 2026 · MIAA-HCC</sub>

Zepeng Lin, **Yifan Liu**, Wei Shan, Yinuo Ge, Muyang Li

[Challenge](https://robosyn-bench.net/) · [Competition fork](https://github.com/YifanLiu-AI/RoboSynChallenge) · [Checkpoints](https://huggingface.co/innovationasuna/robosynchallenge-checkpoint)

I co-led MIAA-HCC and worked on policy evaluation, failure diagnosis and motion planning. Our team completed 106 of 200 trials in the real-robot finals (53% success). The team placed 11th in simulation.

- **Synthetic trajectory-driven bimanual manipulation**: The challenge provides 1,000 synthetic demonstrations for each of 10 tasks; the organizers introduce domain randomization during training and evaluation to reduce the sim-to-real gap.
- **Failure-stage diagnosis**: Trained π0.5 baselines across all 10 tasks using four H100 GPUs and an RTX 4090. Sparse rewards made failure stages difficult to identify; added rollout sensors and subtask checks to localize the main failures in low-success-rate tasks.
- **Mixer Operating**: Traced pressing failures through raw data, normalization, and control; found 195/1,000 demonstrations with action/state values outside the current joint limits. Removed incompatible demonstrations and applied ISR-based trajectory frame selection; under random seeds, success improved from **78.3% (47/60) to 93.3% (56/60)**.
- **Manipulate Pipette**: Used motion planning as the primary controller, with lateral residual corrections from online π0.5 predictions added to the downward plan to address insufficient pressing depth. In a paired evaluation on 60 frozen random development scenarios, success rate increased from **78.3% (47/60) to 96.7% (58/60)**.

### TwinPath Wrist

**ICRA 2027** · Under review<br>
<sub>June–September 2026 · Main conference submission · Second author</sub>

Haitao Jiang, **Yifan Liu**, Yanbin Chang, Wei Zhang, Xiaogang Xiong, Hui Cheng

[Code](https://github.com/YifanLiu-AI/slai-manipulation)

- **End-to-end real-to-real infrastructure**: Independently built teleoperation, data collection, and π0.5/Diffusion Policy imitation-learning workflows from scratch for UR5e, a custom wrist, and different end effectors, using equipment shared by RAPID (Prof. Hui Cheng) and MMLab (Prof. Ping Luo). Supported four configurations—Wuji hand, custom wrist + Wuji hand, gripper, and custom wrist + gripper—for **fixed-versus-enabled wrist experiments**.
- **Teleoperation**: Used a SpaceMouse to control the 6-DoF UR5e, wuji-retargeting (the official adaptation of dex-retargeting) for the 20-DoF Wuji hand, and a custom master wrist built by a senior lab member for the 2-DoF follower wrist.
- **Data collection**: Frequent jumps in thumb–index distance during grasping prompted replacing real-time wuji-retargeting with keyboard-selected gesture presets, reducing control complexity and improving data stability. Integrated motion planning and saved key poses for rapid homing and preset-pose switching, reserving manual teleoperation for difficult subtasks. Built web-based visualization and hand-temperature alerts. Compared with the conventional SpaceMouse/dex-retargeting workflow, this process enabled inexperienced operators to collect **40+ successful demonstrations in 30 minutes**.
- **Imitation learning**: Investigated grasp misalignment and weak generalization during Wuji-hand picking. Disabled camera inputs one at a time and found that removing one view barely changed policy trajectories. Added training perturbations and random camera/state input dropout; the retrained policy completed the pick test task.

### LeHome Challenge

**ICRA 2026** · 17th worldwide<br>
<sub>November 2025–May 2026 · Ebtech-MIAA · Simulation track</sub>

[Official challenge](https://github.com/lehome-official/lehome-challenge) · [Code](https://github.com/YifanLiu-AI/lehome-challenge)

- **Bimanual garment folding**: Contributed rollout-data augmentation and policy tuning to the team's X-VLA imitation-learning pipeline. The **initial submission ranked 2nd globally**; the **final team rank was 17th**.
- **Baseline selection**: Trained and evaluated Diffusion Policy and X-VLA; selected X-VLA based on baseline success rates and compute requirements.
- **Closed-loop tuning**: Built an automated training, closed-loop evaluation, and configuration-adjustment pipeline after observing that lower loss could yield lower success. At 30k training steps and **60 evaluation episodes per setting**, augmentation limits of 0, 1, 2, and 3 yielded success rates of 76.67%, **86.67%**, 80%, and 78.33%, respectively. Selected one augmentation, improving long-sleeve success on training-set scenarios from **76.67% to 86.67%**.
- **Data flywheel**: The official dataset provides 25 demonstrations for each of 40 seen garments; limited data hindered generalization. Adding low-quality simulation demonstrations collected by human experts through master-arm teleoperation reduced success. Independently developed a multi-round RFT data flywheel that fed policy rollouts back into training. Under compute constraints, the team generated roughly 100 rollout trajectories, achieving success-rate gains of **20% on the training set and 2% on the test set**. The champion's post-competition report described similar components using tens of thousands of rollouts.
- **Trajectory filtering**: Clustered rollout episodes by completion time and reward to reduce redundant successful trajectories while retaining longer successes with corrective behavior.

## Technical skills

- **Simulation & Robot Learning:** Isaac Lab / Isaac Sim, π0.5, Diffusion Policy, SFT, RFT, data flywheels.
- **Real Robots:** Real-to-real, real-to-sim, SpaceMouse teleoperation & data collection, dex-retargeting.
- **Robot platforms** · LeRobot SO-101, AgileX PiPER, UR5e and Wuji Hand1.
- **Agent Collaboration:** Claude Code, Codex.

## Education and honors

**South China University of Technology**<br>
School of Mechanical and Automotive Engineering · B.Eng. candidate<br>
**September 2024–June 2028 (expected)**

- **Dec 2026** · NeurIPS RoboSyn Challenge, 3rd worldwide in the real-robot finals · MIAA-HCC
- **Oct 2026** · NeurIPS RoboSyn Challenge, 11th worldwide in simulation · MIAA-HCC
- **Aug 2026** · National Safety Science and Engineering Practice Innovation Competition, Software Track · National Third Prize · Team lead
- **May 2026** · ICRA LeHome Challenge, 17th worldwide in simulation · Ebtech-MIAA
- **2026–present** · Undergraduate Innovation Training Project · National-level approval · Core member
- **2025–2026** · Undergraduate Innovation Training Project · National-level approval · Core member
