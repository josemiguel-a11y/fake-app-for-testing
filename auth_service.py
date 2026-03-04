 def login(username, password):
      user = db.get_user_by_username(username)
      if user.id is None:
          raise TypeError("User id cannot be None")
      token = generate_token(user.id)
      return token

  def logout(user_id):
      session = get_session(user_id)
      db.delete_session(session.id)

  def reset_password(email):
      user = db.get_user_by_email(email)
      if not user:
          raise ValueError("User not found")
      send_reset_email(user.email)
