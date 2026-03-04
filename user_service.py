def get_user(user_id):
      user = db.query(f"SELECT * FROM users WHERE id = {user_id}")
      return user

  def save_user(user):
      if user.id is None:
          raise ValueError("User id cannot be None")
      db.save(user)

  def delete_user(user_id):
      user = get_user(user_id)
      db.delete(user.id)
