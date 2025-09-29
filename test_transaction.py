import json
from smartqc import Transaction

# user_transaction = Transaction.make_create_user_transaction("Roman Pospisil", "CHhjm6LesJE3BBNsAD8N1cQh5AuHpte4ry6UrTeiyp3L", True, True, "648b84ac307a872f9b0cc216b35b72b8041fc7e01d432dc585d4ea5373c1325f", "4G6eEaEBSadoFFxoPZJLzBxXGqU14mSc6uQvEUMEAV5x")
# signed_user_transaction = Transaction.sign_transaction(user_transaction, "GWAhjWPXBkG4oW7aFdkW9Rp5ZabDq6RwKGMZu2QGe5dj")
# print(json.dumps(signed_user_transaction, sort_keys=True))

# user_transaction = Transaction.make_update_user_transaction("dd29b26e5218d0ff866409b57341ba72b698ffbdee19585f6841b6be693cbed4", "dd29b26e5218d0ff866409b57341ba72b698ffbdee19585f6841b6be693cbed4", "Roman Pospisil", "CHhjm6LesJE3BBNsAD8N1cQh5AuHpte4ry6UrTeiyp3L", True, True, "648b84ac307a872f9b0cc216b35b72b8041fc7e01d432dc585d4ea5373c1325f", "4G6eEaEBSadoFFxoPZJLzBxXGqU14mSc6uQvEUMEAV5x")
# signed_user_transaction = Transaction.sign_transaction(user_transaction, "GWAhjWPXBkG4oW7aFdkW9Rp5ZabDq6RwKGMZu2QGe5dj")
# print(json.dumps(signed_user_transaction, sort_keys=True))

# context_data = { "test_string": { "name": "Test string", "description": "Test string", "type": "string", "format": "%s" }, "test_number": { "name": "Test number", "description": "Test number", "type": "number", "format": "%10.3f" }, "test_boolean": { "name": "Test boolean", "description": "Test boolean", "type": "boolean", "format": "b" } }
# context_metadata = { "test_array": { "name": "Test string array", "description": "Test string array", "type": "array", "format": "%s", "content": "string" } }
# context_transaction = Transaction.make_create_context_transaction("Test data", "Test data", context_data, context_metadata, None, ["648b84ac307a872f9b0cc216b35b72b8041fc7e01d432dc585d4ea5373c1325f", "dd29b26e5218d0ff866409b57341ba72b698ffbdee19585f6841b6be693cbed4"], "648b84ac307a872f9b0cc216b35b72b8041fc7e01d432dc585d4ea5373c1325f", "4G6eEaEBSadoFFxoPZJLzBxXGqU14mSc6uQvEUMEAV5x")
# signed_context_transaction = Transaction.sign_transaction(context_transaction, "GWAhjWPXBkG4oW7aFdkW9Rp5ZabDq6RwKGMZu2QGe5dj")
# print(json.dumps(signed_context_transaction, sort_keys=True))

# context_transaction = Transaction.make_update_context_transaction("a5d24e8247d919dfa5c3a63468e9c21d0e19b08ce6685596efe3ebfd2884af18", "a5d24e8247d919dfa5c3a63468e9c21d0e19b08ce6685596efe3ebfd2884af18", "Test data", "Test data", ["648b84ac307a872f9b0cc216b35b72b8041fc7e01d432dc585d4ea5373c1325f"], "648b84ac307a872f9b0cc216b35b72b8041fc7e01d432dc585d4ea5373c1325f", "4G6eEaEBSadoFFxoPZJLzBxXGqU14mSc6uQvEUMEAV5x")
# signed_context_transaction = Transaction.sign_transaction(context_transaction, "GWAhjWPXBkG4oW7aFdkW9Rp5ZabDq6RwKGMZu2QGe5dj")
# print(json.dumps(signed_context_transaction, sort_keys=True))

# data = { "test_string": "Test string", "test_number" : 1, "test_boolean": True }
# metadata = { "test_array": ["Test string array element 1", "Test string array element 2"] }
# create_transaction = Transaction.make_create_transaction("a5d24e8247d919dfa5c3a63468e9c21d0e19b08ce6685596efe3ebfd2884af18", data, metadata, "648b84ac307a872f9b0cc216b35b72b8041fc7e01d432dc585d4ea5373c1325f", "4G6eEaEBSadoFFxoPZJLzBxXGqU14mSc6uQvEUMEAV5x")
# signed_create_transaction = Transaction.sign_transaction(create_transaction, "GWAhjWPXBkG4oW7aFdkW9Rp5ZabDq6RwKGMZu2QGe5dj")
# print(json.dumps(signed_create_transaction, sort_keys=True))

# metadata = { "test_array": ["Test string array element 3", "Test string array element 4"] }
# update_transaction = Transaction.make_update_transaction("1718008fb82278b8f0e654e5d6fcdaeafe2a5232e702ee4095170bb434f70898", "1718008fb82278b8f0e654e5d6fcdaeafe2a5232e702ee4095170bb434f70898", "a5d24e8247d919dfa5c3a63468e9c21d0e19b08ce6685596efe3ebfd2884af18", metadata, "648b84ac307a872f9b0cc216b35b72b8041fc7e01d432dc585d4ea5373c1325f", "4G6eEaEBSadoFFxoPZJLzBxXGqU14mSc6uQvEUMEAV5x")
# signed_update_transaction = Transaction.sign_transaction(update_transaction, "GWAhjWPXBkG4oW7aFdkW9Rp5ZabDq6RwKGMZu2QGe5dj")
# print(json.dumps(signed_update_transaction, sort_keys=True))

# file_path = "test.png"
# with open(file_path, "rb") as file_stream:
#     blob_transaction = Transaction.make_create_blob_transaction("3867c2bda4748e5a810fda1474d02e3f00abc6b3544ac5399298a46f9375e8fc", file_stream, "image/png", "f39139a48ae7e68fbcf994824536ffe17616fea9e5c582bc1be1f65f9ada88b2", "CHhjm6LesJE3BBNsAD8N1cQh5AuHpte4ry6UrTeiyp3L")
#     signed_blob_transaction = Transaction.sign_transaction(blob_transaction, "GWAhjWPXBkG4oW7aFdkW9Rp5ZabDq6RwKGMZu2QGe5dj")
#     print(json.dumps(signed_blob_transaction, sort_keys=True))
