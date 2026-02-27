"""
Question bank for AI Interview Simulator.
Covers: Software Developer, Data Analyst, Product Manager, HR/Marketing
Types: Technical, Behavioral (STAR), HR/General, Coding/Problem-solving
"""

QUESTION_BANK = {
    "Software Developer": {
        "Technical": [
            "Explain the difference between a process and a thread.",
            "What is the time complexity of quicksort in the best, average, and worst cases?",
            "Explain REST vs GraphQL. When would you use one over the other?",
            "What is a deadlock? How do you prevent it?",
            "What are SOLID principles? Give an example of the Single Responsibility Principle.",
            "Explain the difference between SQL and NoSQL databases.",
            "What is a microservices architecture and what are its trade-offs?",
            "What is the difference between authentication and authorization?",
            "Explain how garbage collection works in Java or Python.",
            "What is a design pattern? Describe the Singleton pattern.",
        ],
        "Behavioral": [
            "Tell me about a time you had to debug a critical production issue under pressure.",
            "Describe a situation where you had a disagreement with a team member over a technical decision.",
            "Give an example of when you had to learn a new technology quickly for a project.",
            "Tell me about a project you're most proud of and your specific contribution.",
            "Describe a time when you had to meet a tight deadline. How did you manage it?",
        ],
        "HR / General": [
            "Tell me about yourself and your software development background.",
            "Why do you want to work as a software developer at our company?",
            "Where do you see yourself in 5 years technically?",
            "How do you stay up to date with new technologies and trends?",
            "What is your greatest strength as a developer? What's an area you're working to improve?",
        ],
        "Coding / Problem-solving": [
            "Given an array of integers, find the two numbers that add up to a target sum. Explain your approach and complexity.",
            "How would you reverse a linked list? Walk me through your logic.",
            "Explain how you would detect a cycle in a graph.",
            "How would you design a URL shortener service? Walk through the system design.",
            "Write pseudocode to find the longest common substring of two strings. What's the complexity?",
        ],
    },
    "Data Analyst": {
        "Technical": [
            "Explain the difference between INNER JOIN, LEFT JOIN, and FULL OUTER JOIN with examples.",
            "What is the difference between supervised and unsupervised learning?",
            "How do you handle missing data in a dataset? What are the trade-offs of each approach?",
            "What is overfitting and how do you prevent it?",
            "Explain p-value and statistical significance in layman's terms.",
            "What is the difference between mean, median, and mode? When is each most useful?",
            "What is a confusion matrix and what metrics can you derive from it?",
            "Explain the ETL process.",
            "What is dimensionality reduction? Name two techniques.",
            "What's the difference between a data warehouse and a data lake?",
        ],
        "Behavioral": [
            "Describe a time when your data analysis led to a significant business decision.",
            "Tell me about a situation where your data told a story that surprised stakeholders.",
            "Give an example of when you had to clean a very messy dataset. How did you approach it?",
            "Tell me about a time you had to explain complex data findings to a non-technical audience.",
            "Describe a project where you collaborated with engineers or business teams to deliver insights.",
        ],
        "HR / General": [
            "Walk me through your data analysis workflow from raw data to insights.",
            "What tools and languages do you use for data analysis (SQL, Python, R, Tableau, etc.)?",
            "Why are you passionate about data analytics?",
            "How do you prioritize when you have multiple analysis requests?",
            "What is the most interesting data project you've worked on?",
        ],
        "Coding / Problem-solving": [
            "Write a SQL query to find the top 3 highest-selling products per region.",
            "Given a dataset with duplicate rows, how would you deduplicate using pandas? Show your approach.",
            "How would you calculate a 7-day rolling average of sales in Python?",
            "Describe how you would approach building a churn prediction model from scratch.",
            "You have a table with customer transactions. Write SQL to find customers who purchased in January but not in February.",
        ],
    },
    "Product Manager": {
        "Technical": [
            "What is an A/B test? How do you determine sample size and statistical significance?",
            "Explain the difference between a product roadmap and a product backlog.",
            "What metrics would you use to measure the success of a new feature launch?",
            "What is the difference between OKRs and KPIs?",
            "How do you prioritize features using a framework like RICE or MoSCoW?",
            "Explain the concept of product-market fit. How do you measure it?",
            "What is a user story and how do you write a good one?",
            "What is technical debt and how does it affect product decisions?",
            "Explain the difference between a product vision and a product strategy.",
            "How do you approach building a product for a new market segment?",
        ],
        "Behavioral": [
            "Tell me about a feature you drove from idea to launch. What was the impact?",
            "Describe a time you had to kill a feature or project. How did you make and communicate that decision?",
            "Give an example of when engineering and design disagreed with your product decision.",
            "Tell me about a time you used customer feedback to pivot or change direction.",
            "Describe a product failure you were involved in and what you learned from it.",
        ],
        "HR / General": [
            "What does being a great product manager mean to you?",
            "How do you balance user needs, business goals, and technical constraints?",
            "How do you work with engineering teams to estimate and plan sprints?",
            "How do you gather and synthesize user research?",
            "Where do you see the future of product management heading?",
        ],
        "Coding / Problem-solving": [
            "How would you design a notification system for a social media app? Walk through the key decisions.",
            "You're PM for a ride-sharing app. DAU has dropped 15% this week. How do you diagnose and respond?",
            "Design a feature to improve user retention for a SaaS product with 20% monthly churn.",
            "How would you prioritize a backlog of 50 feature requests with limited engineering resources?",
            "Estimate the market size for a food delivery app in a city of 2 million people.",
        ],
    },
    "HR / Marketing": {
        "Technical": [
            "What is the difference between recruitment and talent acquisition?",
            "Explain the concept of employer branding and its importance.",
            "What are the key components of a performance management system?",
            "What is the difference between B2B and B2C marketing strategies?",
            "Explain the concept of customer lifetime value (CLV) and how to calculate it.",
            "What is a marketing funnel? Describe TOFU, MOFU, and BOFU.",
            "What KPIs do you track for an email marketing campaign?",
            "What is SEO and how does content marketing support it?",
            "Explain the difference between inbound and outbound marketing.",
            "What is an employee net promoter score (eNPS) and how is it used?",
        ],
        "Behavioral": [
            "Tell me about a successful recruitment campaign you designed and executed.",
            "Describe a time you had to handle a difficult employee relations situation.",
            "Give an example of a marketing campaign that didn't perform as expected. What did you do?",
            "Tell me about a time you successfully improved employee engagement.",
            "Describe a situation where you had to manage multiple competing priorities.",
        ],
        "HR / General": [
            "Tell me about yourself and your HR/Marketing background.",
            "Why are you passionate about people/marketing?",
            "How do you stay current with trends in HR/Marketing?",
            "How do you measure the success of your HR or Marketing initiatives?",
            "What's the most creative campaign or HR initiative you've been part of?",
        ],
        "Coding / Problem-solving": [
            "How would you design an onboarding program for 50 new hires joining remotely?",
            "You have a marketing budget of $10,000. How would you allocate it across channels to maximize leads?",
            "Design a retention strategy for a company experiencing high employee turnover in engineering roles.",
            "How would you launch a brand awareness campaign for a B2B SaaS product with zero existing presence?",
            "You need to reduce time-to-hire from 45 days to 20 days. Walk through your approach.",
        ],
    },
}

IDEAL_ANSWER_HINTS = {
    "Software Developer": {
        "Technical": "Look for: accurate technical definitions, understanding of trade-offs, real-world examples, mention of edge cases.",
        "Behavioral": "Look for: STAR structure (Situation, Task, Action, Result), specific measurable outcomes, ownership of actions.",
        "HR / General": "Look for: clarity, self-awareness, alignment with role, genuine enthusiasm, concrete examples.",
        "Coding / Problem-solving": "Look for: problem decomposition, correct algorithm choice, time/space complexity awareness, edge case handling.",
    },
    "Data Analyst": {
        "Technical": "Look for: correct statistical/technical terminology, practical application awareness, tool familiarity.",
        "Behavioral": "Look for: STAR structure, quantified impact, data-driven decision making mindset.",
        "HR / General": "Look for: passion for data, structured thinking, communication skills, tool knowledge.",
        "Coding / Problem-solving": "Look for: correct SQL/Python logic, efficiency considerations, clean data thinking.",
    },
    "Product Manager": {
        "Technical": "Look for: framework knowledge (RICE, OKRs), metrics mindset, understanding of agile/scrum.",
        "Behavioral": "Look for: cross-functional collaboration, data-informed decisions, leadership without authority.",
        "HR / General": "Look for: customer empathy, strategic thinking, communication, prioritization mindset.",
        "Coding / Problem-solving": "Look for: structured problem-solving, hypothesis-driven thinking, clear assumptions.",
    },
    "HR / Marketing": {
        "Technical": "Look for: domain knowledge of HR/marketing concepts, metrics awareness, process knowledge.",
        "Behavioral": "Look for: people skills, empathy, initiative, measurable results.",
        "HR / General": "Look for: passion for people/brand, creativity, adaptability, communication.",
        "Coding / Problem-solving": "Look for: strategic thinking, resource allocation logic, prioritization, creativity.",
    },
}
