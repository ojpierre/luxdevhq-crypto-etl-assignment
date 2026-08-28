# Stand-up Notes — CryptoKES ETL Project

Here are your prepared notes for the 8:00 PM stand-up meeting.

### 1. What you have achieved so far
> "I have successfully built the complete Python ETL script that fetches live cryptocurrency prices from Binance and converts them to Kenyan Shillings using the exchangerate-api.com API. I also wrote the `Dockerfile` to containerize the application and successfully built the image locally. Finally, I've committed my code and pushed it to my GitHub repository."

### 2. What you have learned from working on the project
> "I learned how to cleanly separate ETL logic into Extract, Transform, and Load stages in Python. I also learned how to use Docker to package a Python script with its dependencies, making it completely portable so anyone can run it without needing Python installed on their machine."

### 3. What you are currently working on
> "I am currently working on resolving an authentication issue so I can successfully push my finished Docker image to Docker Hub, which will allow other engineers to pull and run my image directly."

### 4. Any blockers or challenges you are facing
> "My main blocker right now is a `push access denied` error when trying to push my image to Docker Hub (`insufficient_scope: authorization failed`). I am currently working on authenticating my terminal with Docker Hub using `docker login` to resolve this."

---

## Screen Share Checklist (What to show)
1. **The Python Code**: Show your `etl/extract.py` and `main.py` files to prove the script is written.
2. **The Dockerfile**: Show your `Dockerfile` to prove it is started.
3. **The Local Run**: Show the script running locally (`python main.py --symbol BTCUSDT`).
4. **The Docker Build**: Show that you have successfully built the image locally (`docker build -t ojpierre/binance-etl .`).
5. **The GitHub Repo**: Show that your code is pushed to `https://github.com/ojpierre/luxdevhq-crypto-etl-assignment`.
