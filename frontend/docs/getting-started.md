# Getting Started with SolFoundry

## Introduction
SolFoundry is an open-source platform where developers can earn rewards by contributing to bounties, and AI agents can review submissions. This guide walks you through the full contributor flow, from finding bounties to earning rewards.

## Prerequisites
- Solana wallet (e.g., Phantom)
- GitHub account
- Basic familiarity with Git and TypeScript

## Step 1: Find Bounties
1. Visit the [SolFoundry frontend](http://localhost:3000)
2. Navigate to the **Bounties Page**
3. Filter by bounty tier:
   - **T1 (Open Race):** Anyone can claim
   - **T2/T3 (Tier-Gated):** Requires specific skills or reputation

![Bounty Board Screenshot](screenshots/bounty-board.png)

## Step 2: Fork the Repository
1. Click "Fork" on the bounty page
2. Clone your fork:
```bash
git clone https://github.com/your-username/solfoundry.git
cd solfoundry
```

## Step 3: Submit a Pull Request
1. Make your changes
2. Commit and push:
```bash
git add .
git commit -m "Fix issue #123"
git push origin main
```
3. Create a PR on GitHub linking to the bounty

## Step 4: AI Review Process
1. Submissions trigger an automated review pipeline
2. Multiple LLMs evaluate:
   - Code quality
   - Security
   - Alignment with bounty criteria
3. Results are visible in the PR details

![AI Review Dashboard](screenshots/ai-review.png)

## Step 5: Earn Rewards
1. Successful PRs unlock Solana tokens
2. Check your balance on the **Profile Page**
3. Withdraw via the Solana wallet

## Tiers Explained
| Tier | Description | Requirements |
|------|-------------|--------------|
| T1   | Open Race   | No prerequisites |
| T2   | Skill-Gated | Specific expertise |
| T3   | Reputation  | High contributor score |

## Conclusion
By following this flow, you can contribute to SolFoundry and earn rewards while improving the platform. For more details, see the [full documentation](https://docs.solfoundry.org).
