1. Which issues were the easiest to fix, and which were the hardest? Why?
Easiest and hardest issues:

The easiest issues were indentation and missing comments — simple to fix.

The hardest were logic and warning fixes because they needed understanding of code flow.
2. Did the static analysis tools report any false positives? If so, describe one example.
 False positives:

Yes, one warning showed an unused variable, but it was actually used later in the code.
3. How would you integrate static analysis tools into your actual software development
workflow? Consider continuous integration (CI) or local development practices.
Integration in workflow:

I would run tools like pylint or flake8 before each commit and include them in CI to catch errors early.

4. What tangible improvements did you observe in the code quality, readability, or potential
robustness after applying the fixes?
Improvements observed:

The code became cleaner, easier to read, and more reliable after fixing the issues.