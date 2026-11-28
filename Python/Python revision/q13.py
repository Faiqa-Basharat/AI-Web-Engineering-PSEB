def check_guesses(secret, guesses, max_tries=5):
  for attempts, guess in enumerate(guesses,start=1):
    if attempts > max_tries:
      break
    if guess == secret:
      return f"Won in {attempts} tries"
  return f"Lost, the number was {secret}"

print(check_guesses(7, [3, 9, 7]))
print(check_guesses(7, [1, 2, 3, 4, 5, 7]))