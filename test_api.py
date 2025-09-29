import json
from smartqc import API
from smartqc import JWT
from smartqc import Transaction

api = API("http://192.168.1.238:8080", "smartqc")
# api = API("http://localhost:8080", "smartqc")

# token = JWT.token("ef59a21eeff65e8ab858f5994039992fc9bed5b9001418aba8276a06fd17616b", "2Jzgaj8qeimMDMbYP1vHq8ZL9suWUs5Ujt6QonPFjK81")
# user_transaction = Transaction.make_create_user_transaction("Roman Pospisil", "6NBHrqNurR9CFL1JFptidYqQapRysWvFRiETVMppe7R7", True, True, "ef59a21eeff65e8ab858f5994039992fc9bed5b9001418aba8276a06fd17616b", "CHhjm6LesJE3BBNsAD8N1cQh5AuHpte4ry6UrTeiyp3L")
# signed_user_transaction = Transaction.sign_transaction(user_transaction, "2Jzgaj8qeimMDMbYP1vHq8ZL9suWUs5Ujt6QonPFjK81")
# response = api.put_user_transaction(signed_user_transaction, token)
# if "error" in response:
#     print(f"Error: {response['error']}, Details: {response.get('details', 'No details')}")
# else:
#     print("userId: ", response)

# token = JWT.token("ef59a21eeff65e8ab858f5994039992fc9bed5b9001418aba8276a06fd17616b", "2Jzgaj8qeimMDMbYP1vHq8ZL9suWUs5Ujt6QonPFjK81")
# user_transaction = Transaction.make_update_user_transaction("40a921846de488c4fa71eae4d2498eeb550e5729c2c9db86884f58aaac7bf5f0", "40a921846de488c4fa71eae4d2498eeb550e5729c2c9db86884f58aaac7bf5f0", "Pospisil Roman", "6NBHrqNurR9CFL1JFptidYqQapRysWvFRiETVMppe7R7", False, False, "ef59a21eeff65e8ab858f5994039992fc9bed5b9001418aba8276a06fd17616b", "CHhjm6LesJE3BBNsAD8N1cQh5AuHpte4ry6UrTeiyp3L")
# signed_user_transaction = Transaction.sign_transaction(user_transaction, "2Jzgaj8qeimMDMbYP1vHq8ZL9suWUs5Ujt6QonPFjK81")
# response = api.put_user_transaction(signed_user_transaction, token)
# if "error" in response:
#     print(f"Error: {response['error']}, Details: {response.get('details', 'No details')}")
# else:
#     print("id: ", response)

# token = JWT.token("ef59a21eeff65e8ab858f5994039992fc9bed5b9001418aba8276a06fd17616b", "2Jzgaj8qeimMDMbYP1vHq8ZL9suWUs5Ujt6QonPFjK81")
# response = api.get_user_transaction("40a921846de488c4fa71eae4d2498eeb550e5729c2c9db86884f58aaac7bf5f0", token)
# if "error" in response:
#     print(f"Error: {response['error']}, Details: {response.get('details', 'No details')}")
# else:
#     print("user: ", response)

token = JWT.token("ef59a21eeff65e8ab858f5994039992fc9bed5b9001418aba8276a06fd17616b", "2Jzgaj8qeimMDMbYP1vHq8ZL9suWUs5Ujt6QonPFjK81")
response = api.get_user_transactions(token)
if "error" in response:
    print(f"Error: {response['error']}, Details: {response.get('details', 'No details')}")
else:
    print("users: ", response)

# token = JWT.token("ef59a21eeff65e8ab858f5994039992fc9bed5b9001418aba8276a06fd17616b", "2Jzgaj8qeimMDMbYP1vHq8ZL9suWUs5Ujt6QonPFjK81")
# response = api.get_state_user_transaction("40a921846de488c4fa71eae4d2498eeb550e5729c2c9db86884f58aaac7bf5f0", token)
# if "error" in response:
#     print(f"Error: {response['error']}, Details: {response.get('details', 'No details')}")
# else:
#     print("user: ", response)

# token = JWT.token("ef59a21eeff65e8ab858f5994039992fc9bed5b9001418aba8276a06fd17616b", "2Jzgaj8qeimMDMbYP1vHq8ZL9suWUs5Ujt6QonPFjK81")
# response = api.get_state_user_transactions(token)
# if "error" in response:
#     print(f"Error: {response['error']}, Details: {response.get('details', 'No details')}")
# else:
#     print("users: ", response)

# token = JWT.token("ef59a21eeff65e8ab858f5994039992fc9bed5b9001418aba8276a06fd17616b", "2Jzgaj8qeimMDMbYP1vHq8ZL9suWUs5Ujt6QonPFjK81")
# BigchainDB without using searchable
# context_data = { "blob": { "name": "Blob", "description": "Reference to a single blob object", "type": "relation", "parent": "blobs" }, "boolean_array": { "name": "Array of booleans", "description": "List of boolean values", "type": "array", "content": "boolean" }, "number": { "name": "Numeric value", "description": "A single numeric value", "format": "%10.3f", "type": "number" }, "object_array": { "name": "Array of objects", "description": "List of structured objects", "type": "array", "content": { "number": { "name": "Number field", "description": "A numeric field within the object array", "type": "number" }, "boolean": { "name": "Boolean field", "description": "A boolean field within the object array", "type": "boolean" }, "string": { "name": "String field", "description": "A string field within the object array", "type": "string" } } }, "string": { "name": "String value", "description": "A single string value", "type": "string" }, "user_array": { "name": "Array of users", "description": "List of references to user entities", "type": "array", "content": "relation", "parent": "users" } }
# context_metadata = { "blob_array": { "name": "Array of blobs", "description": "List of references to blob objects", "type": "array", "content": "relation", "parent": "blobs" }, "boolean": { "name": "Boolean value", "description": "A true or false value", "type": "boolean" }, "number_array": { "name": "Array of numbers", "description": "List of numeric values", "type": "array", "content": "number" }, "object": { "number": { "name": "Number field", "description": "A numeric field within the object", "type": "number" }, "data_boolean": { "name": "Boolean field", "description": "A boolean field within the object", "type": "boolean" }, "data_string": { "name": "String field", "description": "A string field within the object", "type": "string" }, "name": "Object", "description": "A structured object with multiple fields", "type": "object" }, "string_array": { "name": "Array of strings", "description": "List of string values", "type": "array", "content": "string" }, "user": { "name": "User", "description": "Reference to a user entity", "type": "relation", "parent": "users" } }
# Hyperledger using searchable
# context_data = { "blob": { "name": "Blob", "description": "Reference to a single blob object", "type": "relation", "parent": "blobs" }, "boolean_array": { "name": "Array of booleans", "description": "List of boolean values", "type": "array", "content": "boolean" }, "number": { "name": "Numeric value", "description": "A single numeric value", "format": "%10.3f", "type": "number" }, "object_array": { "name": "Array of objects", "description": "List of structured objects", "type": "array", "content": { "number": { "name": "Number field", "description": "A numeric field within the object array", "type": "number" }, "boolean": { "name": "Boolean field", "description": "A boolean field within the object array", "type": "boolean" }, "string": { "name": "String field", "description": "A string field within the object array", "type": "string", "searchable": True } } }, "string": { "name": "String value", "description": "A single string value", "type": "string", "searchable": True }, "user_array": { "name": "Array of users", "description": "List of references to user entities", "type": "array", "content": "relation", "parent": "users" } }
# context_metadata = { "blob_array": { "name": "Array of blobs", "description": "List of references to blob objects", "type": "array", "content": "relation", "parent": "blobs" }, "boolean": { "name": "Boolean value", "description": "A true or false value", "type": "boolean" }, "number_array": { "name": "Array of numbers", "description": "List of numeric values", "type": "array", "content": "number" }, "object": { "number": { "name": "Number field", "description": "A numeric field within the object", "type": "number" }, "data_boolean": { "name": "Boolean field", "description": "A boolean field within the object", "type": "boolean" }, "data_string": { "name": "String field", "description": "A string field within the object", "type": "string" }, "name": "Object", "description": "A structured object with multiple fields", "type": "object" }, "string_array": { "name": "Array of strings", "description": "List of string values", "type": "array", "content": "string", "searchable": True }, "user": { "name": "User", "description": "Reference to a user entity", "type": "relation", "parent": "users" } }
# context_transaction = Transaction.make_create_context_transaction("Test data 1", "Test data 1", context_data, context_metadata, None, ["ef59a21eeff65e8ab858f5994039992fc9bed5b9001418aba8276a06fd17616b", "40a921846de488c4fa71eae4d2498eeb550e5729c2c9db86884f58aaac7bf5f0"], ["ef59a21eeff65e8ab858f5994039992fc9bed5b9001418aba8276a06fd17616b", "40a921846de488c4fa71eae4d2498eeb550e5729c2c9db86884f58aaac7bf5f0"], "ef59a21eeff65e8ab858f5994039992fc9bed5b9001418aba8276a06fd17616b", "CHhjm6LesJE3BBNsAD8N1cQh5AuHpte4ry6UrTeiyp3L")
# signed_context_transaction = Transaction.sign_transaction(context_transaction, "2Jzgaj8qeimMDMbYP1vHq8ZL9suWUs5Ujt6QonPFjK81")
# response = api.put_context_transaction(signed_context_transaction, token)
# if "error" in response:
#     print(f"Error: {response['error']}, Details: {response.get('details', 'No details')}")
# else:
#     print("contextId: ", response)

# token = JWT.token("ef59a21eeff65e8ab858f5994039992fc9bed5b9001418aba8276a06fd17616b", "2Jzgaj8qeimMDMbYP1vHq8ZL9suWUs5Ujt6QonPFjK81")
# context_transaction = Transaction.make_update_context_transaction("671bfcf905500aac054dac10a846bcd2630a0e69b9efc9b6f4dcac456524cf49", "671bfcf905500aac054dac10a846bcd2630a0e69b9efc9b6f4dcac456524cf49", "Test data 1", "Test data 1", ["ef59a21eeff65e8ab858f5994039992fc9bed5b9001418aba8276a06fd17616b"], ["ef59a21eeff65e8ab858f5994039992fc9bed5b9001418aba8276a06fd17616b"], "ef59a21eeff65e8ab858f5994039992fc9bed5b9001418aba8276a06fd17616b", "CHhjm6LesJE3BBNsAD8N1cQh5AuHpte4ry6UrTeiyp3L")
# signed_context_transaction = Transaction.sign_transaction(context_transaction, "2Jzgaj8qeimMDMbYP1vHq8ZL9suWUs5Ujt6QonPFjK81")
# response = api.put_context_transaction(signed_context_transaction, token)
# if "error" in response:
#     print(f"Error: {response['error']}, Details: {response.get('details', 'No details')}")
# else:
#     print("id: ", response)

# token = JWT.token("ef59a21eeff65e8ab858f5994039992fc9bed5b9001418aba8276a06fd17616b", "2Jzgaj8qeimMDMbYP1vHq8ZL9suWUs5Ujt6QonPFjK81")
# context_data = { "relation": { "name": "Related context", "description": "Reference to a related context object", "type": "relation", "parent": "671bfcf905500aac054dac10a846bcd2630a0e69b9efc9b6f4dcac456524cf49" } }
# context_metadata = { "relation_array": { "name": "List of related contexts", "description": "Array of references to related context objects", "type": "array", "content": "relation", "parent": "671bfcf905500aac054dac10a846bcd2630a0e69b9efc9b6f4dcac456524cf49" } }
# context_transaction = Transaction.make_create_context_transaction("Test data 2", "Test data 2", context_data, context_metadata, None, ["ef59a21eeff65e8ab858f5994039992fc9bed5b9001418aba8276a06fd17616b", "40a921846de488c4fa71eae4d2498eeb550e5729c2c9db86884f58aaac7bf5f0"], ["ef59a21eeff65e8ab858f5994039992fc9bed5b9001418aba8276a06fd17616b", "40a921846de488c4fa71eae4d2498eeb550e5729c2c9db86884f58aaac7bf5f0"], "ef59a21eeff65e8ab858f5994039992fc9bed5b9001418aba8276a06fd17616b", "CHhjm6LesJE3BBNsAD8N1cQh5AuHpte4ry6UrTeiyp3L")
# signed_context_transaction = Transaction.sign_transaction(context_transaction, "2Jzgaj8qeimMDMbYP1vHq8ZL9suWUs5Ujt6QonPFjK81")
# response = api.put_context_transaction(signed_context_transaction, token)
# if "error" in response:
#     print(f"Error: {response['error']}, Details: {response.get('details', 'No details')}")
# else:
#     print("contextId: ", response)

# token = JWT.token("ef59a21eeff65e8ab858f5994039992fc9bed5b9001418aba8276a06fd17616b", "2Jzgaj8qeimMDMbYP1vHq8ZL9suWUs5Ujt6QonPFjK81")
# response = api.get_context_transaction("671bfcf905500aac054dac10a846bcd2630a0e69b9efc9b6f4dcac456524cf49", token)
# if "error" in response:
#     print(f"Error: {response['error']}, Details: {response.get('details', 'No details')}")
# else:
#     print("context: ", response)

# token = JWT.token("ef59a21eeff65e8ab858f5994039992fc9bed5b9001418aba8276a06fd17616b", "2Jzgaj8qeimMDMbYP1vHq8ZL9suWUs5Ujt6QonPFjK81")
# response = api.get_context_transactions(token)
# if "error" in response:
#     print(f"Error: {response['error']}, Details: {response.get('details', 'No details')}")
# else:
#     print("contexts: ", response)

# token = JWT.token("ef59a21eeff65e8ab858f5994039992fc9bed5b9001418aba8276a06fd17616b", "2Jzgaj8qeimMDMbYP1vHq8ZL9suWUs5Ujt6QonPFjK81")
# response = api.get_state_context_transaction("671bfcf905500aac054dac10a846bcd2630a0e69b9efc9b6f4dcac456524cf49", token)
# if "error" in response:
#     print(f"Error: {response['error']}, Details: {response.get('details', 'No details')}")
# else:
#    print("context: ", response)

# token = JWT.token("ef59a21eeff65e8ab858f5994039992fc9bed5b9001418aba8276a06fd17616b", "2Jzgaj8qeimMDMbYP1vHq8ZL9suWUs5Ujt6QonPFjK81")
# response = api.get_state_context_transactions(token)
# if "error" in response:
#     print(f"Error: {response['error']}, Details: {response.get('details', 'No details')}")
# else:
#     print("contexts: ", response)

# file_path = "test.png"
# with open(file_path, "rb") as file_stream:
#     token = JWT.token("ef59a21eeff65e8ab858f5994039992fc9bed5b9001418aba8276a06fd17616b", "2Jzgaj8qeimMDMbYP1vHq8ZL9suWUs5Ujt6QonPFjK81")
#     blob_transaction = Transaction.make_create_blob_transaction("671bfcf905500aac054dac10a846bcd2630a0e69b9efc9b6f4dcac456524cf49", file_stream, "image/png", "ef59a21eeff65e8ab858f5994039992fc9bed5b9001418aba8276a06fd17616b", "CHhjm6LesJE3BBNsAD8N1cQh5AuHpte4ry6UrTeiyp3L")
#     signed_blob_transaction = Transaction.sign_transaction(blob_transaction, "2Jzgaj8qeimMDMbYP1vHq8ZL9suWUs5Ujt6QonPFjK81")
#     response = api.put_blob_transaction(signed_blob_transaction, file_stream, token)
#     if "error" in response:
#         print(f"Error: {response['error']}, Details: {response.get('details', 'No details')}")
#     else:
#         print("blobId: ", response)

# token = JWT.token("ef59a21eeff65e8ab858f5994039992fc9bed5b9001418aba8276a06fd17616b", "2Jzgaj8qeimMDMbYP1vHq8ZL9suWUs5Ujt6QonPFjK81")
# blob_transaction = Transaction.make_update_blob_transaction("c2b2a2962ef95d039f386f45f8d2a4d1bafc729dbda4330eabf08f712d418730", "c2b2a2962ef95d039f386f45f8d2a4d1bafc729dbda4330eabf08f712d418730", "671bfcf905500aac054dac10a846bcd2630a0e69b9efc9b6f4dcac456524cf49", "ef59a21eeff65e8ab858f5994039992fc9bed5b9001418aba8276a06fd17616b", "CHhjm6LesJE3BBNsAD8N1cQh5AuHpte4ry6UrTeiyp3L")
# signed_blob_transaction = Transaction.sign_transaction(blob_transaction, "2Jzgaj8qeimMDMbYP1vHq8ZL9suWUs5Ujt6QonPFjK81")
# response = api.put_blob_transaction(signed_blob_transaction, None, token)
# if "error" in response:
#     print(f"Error: {response['error']}, Details: {response.get('details', 'No details')}")
# else:
#     print("id: ", response)

# token = JWT.token("ef59a21eeff65e8ab858f5994039992fc9bed5b9001418aba8276a06fd17616b", "2Jzgaj8qeimMDMbYP1vHq8ZL9suWUs5Ujt6QonPFjK81")
# response = api.get_blob_transaction("c2b2a2962ef95d039f386f45f8d2a4d1bafc729dbda4330eabf08f712d418730", token)
# if "error" in response:
#     print(f"Error: {response['error']}, Details: {response.get('details', 'No details')}")
# else:
#     print("blob: ", response)

# token = JWT.token("ef59a21eeff65e8ab858f5994039992fc9bed5b9001418aba8276a06fd17616b", "2Jzgaj8qeimMDMbYP1vHq8ZL9suWUs5Ujt6QonPFjK81")
# blob_data = api.get_blob_transaction_data("c2b2a2962ef95d039f386f45f8d2a4d1bafc729dbda4330eabf08f712d418730", token)
# if blob_data:
#     with open("downloaded.png", "wb") as f:
#         f.write(blob_data.read())

# token = JWT.token("ef59a21eeff65e8ab858f5994039992fc9bed5b9001418aba8276a06fd17616b", "2Jzgaj8qeimMDMbYP1vHq8ZL9suWUs5Ujt6QonPFjK81")
# response = api.get_state_blob_transaction("c2b2a2962ef95d039f386f45f8d2a4d1bafc729dbda4330eabf08f712d418730", token)
# if "error" in response:
#     print(f"Error: {response['error']}, Details: {response.get('details', 'No details')}")
# else:
#     print("blob: ", response)

# token = JWT.token("ef59a21eeff65e8ab858f5994039992fc9bed5b9001418aba8276a06fd17616b", "2Jzgaj8qeimMDMbYP1vHq8ZL9suWUs5Ujt6QonPFjK81")
# data = { "blob": "c2b2a2962ef95d039f386f45f8d2a4d1bafc729dbda4330eabf08f712d418730", "boolean_array": [ True, False ], "number": 1, "object_array": [ { "number": 2, "boolean": True, "string": "Test data string 1" }, { "number": 3, "boolean": False, "string": "Test data string 2" } ], "string": "Test data string 3", "user_array": [ "ef59a21eeff65e8ab858f5994039992fc9bed5b9001418aba8276a06fd17616b", "40a921846de488c4fa71eae4d2498eeb550e5729c2c9db86884f58aaac7bf5f0" ] }
# metadata = { "blob_array": [ "c2b2a2962ef95d039f386f45f8d2a4d1bafc729dbda4330eabf08f712d418730", "c2b2a2962ef95d039f386f45f8d2a4d1bafc729dbda4330eabf08f712d418730" ], "boolean": False, "number_array": [ 4, 5 ], "object": { "number": 6, "data_boolean": True, "data_string": "Test metadata string 1" }, "string_array": ["Test metadata string 2", "Test metadata string 3"], "user": "ef59a21eeff65e8ab858f5994039992fc9bed5b9001418aba8276a06fd17616b" }
# create_transaction = Transaction.make_create_transaction("671bfcf905500aac054dac10a846bcd2630a0e69b9efc9b6f4dcac456524cf49", data, metadata, "ef59a21eeff65e8ab858f5994039992fc9bed5b9001418aba8276a06fd17616b", "CHhjm6LesJE3BBNsAD8N1cQh5AuHpte4ry6UrTeiyp3L")
# signed_create_transaction = Transaction.sign_transaction(create_transaction, "2Jzgaj8qeimMDMbYP1vHq8ZL9suWUs5Ujt6QonPFjK81")
# response = api.put_transaction(signed_create_transaction, token)
# if "error" in response:
#     print(f"Error: {response['error']}, Details: {response.get('details', 'No details')}")
# else:
#     print("transactionId: ", response)

# token = JWT.token("ef59a21eeff65e8ab858f5994039992fc9bed5b9001418aba8276a06fd17616b", "2Jzgaj8qeimMDMbYP1vHq8ZL9suWUs5Ujt6QonPFjK81")
# metadata = { "blob_array": [ "c2b2a2962ef95d039f386f45f8d2a4d1bafc729dbda4330eabf08f712d418730", "c2b2a2962ef95d039f386f45f8d2a4d1bafc729dbda4330eabf08f712d418730" ], "boolean": True, "number_array": [ -4, -5 ], "object": { "number": -6, "data_boolean": False, "data_string": "Test metadata string 4" }, "string_array": ["Test metadata string 5", "Test metadata string 6"], "user": "ef59a21eeff65e8ab858f5994039992fc9bed5b9001418aba8276a06fd17616b" }
# update_transaction = Transaction.make_update_transaction("fda4888a4556dda351fa9159e3ff0b5b0089399e12c90df5f901a5c0ffb3254b", "fda4888a4556dda351fa9159e3ff0b5b0089399e12c90df5f901a5c0ffb3254b", "671bfcf905500aac054dac10a846bcd2630a0e69b9efc9b6f4dcac456524cf49", metadata, "ef59a21eeff65e8ab858f5994039992fc9bed5b9001418aba8276a06fd17616b", "CHhjm6LesJE3BBNsAD8N1cQh5AuHpte4ry6UrTeiyp3L")
# signed_update_transaction = Transaction.sign_transaction(update_transaction, "2Jzgaj8qeimMDMbYP1vHq8ZL9suWUs5Ujt6QonPFjK81")
# response = api.put_transaction(signed_update_transaction, token)
# if "error" in response:
#     print(f"Error: {response['error']}, Details: {response.get('details', 'No details')}")
# else:
#     print("transactionId: ", response)

# token = JWT.token("ef59a21eeff65e8ab858f5994039992fc9bed5b9001418aba8276a06fd17616b", "2Jzgaj8qeimMDMbYP1vHq8ZL9suWUs5Ujt6QonPFjK81")
# data = { "relation": "fda4888a4556dda351fa9159e3ff0b5b0089399e12c90df5f901a5c0ffb3254b" }
# metadata = { "relation_array": [ "fda4888a4556dda351fa9159e3ff0b5b0089399e12c90df5f901a5c0ffb3254b" ] }
# create_transaction = Transaction.make_create_transaction("57966bc220f4b3a4c4c72c2dbda5b3c4320017d9c9683baff551872e608a493f", data, metadata, "ef59a21eeff65e8ab858f5994039992fc9bed5b9001418aba8276a06fd17616b", "CHhjm6LesJE3BBNsAD8N1cQh5AuHpte4ry6UrTeiyp3L")
# signed_create_transaction = Transaction.sign_transaction(create_transaction, "2Jzgaj8qeimMDMbYP1vHq8ZL9suWUs5Ujt6QonPFjK81")
# response = api.put_transaction(signed_create_transaction, token)
# if "error" in response:
#     print(f"Error: {response['error']}, Details: {response.get('details', 'No details')}")
# else:
#     print("transactionId: ", response)

# BigchainDB only
# token = JWT.token("ef59a21eeff65e8ab858f5994039992fc9bed5b9001418aba8276a06fd17616b", "2Jzgaj8qeimMDMbYP1vHq8ZL9suWUs5Ujt6QonPFjK81")
# response = api.get_transaction("fda4888a4556dda351fa9159e3ff0b5b0089399e12c90df5f901a5c0ffb3254b", token)
# if "error" in response:
#     print(f"Error: {response['error']}, Details: {response.get('details', 'No details')}")
# else:
#     print("transaction: ", response)

# token = JWT.token("ef59a21eeff65e8ab858f5994039992fc9bed5b9001418aba8276a06fd17616b", "2Jzgaj8qeimMDMbYP1vHq8ZL9suWUs5Ujt6QonPFjK81")
# response = api.get_transactions_by_asset_id("fda4888a4556dda351fa9159e3ff0b5b0089399e12c90df5f901a5c0ffb3254b", token)
# if "error" in response:
#     print(f"Error: {response['error']}, Details: {response.get('details', 'No details')}")
# else:
#     print("transactions: ", response)

# token = JWT.token("ef59a21eeff65e8ab858f5994039992fc9bed5b9001418aba8276a06fd17616b", "2Jzgaj8qeimMDMbYP1vHq8ZL9suWUs5Ujt6QonPFjK81")
# response = api.get_transactions_by_context_id("671bfcf905500aac054dac10a846bcd2630a0e69b9efc9b6f4dcac456524cf49", token)
# if "error" in response:
#     print(f"Error: {response['error']}, Details: {response.get('details', 'No details')}")
# else:
#     print("transactions: ", response)

# token = JWT.token("ef59a21eeff65e8ab858f5994039992fc9bed5b9001418aba8276a06fd17616b", "2Jzgaj8qeimMDMbYP1vHq8ZL9suWUs5Ujt6QonPFjK81")
# response = api.get_transactions_by_parent_id("fda4888a4556dda351fa9159e3ff0b5b0089399e12c90df5f901a5c0ffb3254b", token)
# if "error" in response:
#     print(f"Error: {response['error']}, Details: {response.get('details', 'No details')}")
# else:
#     print("transactions: ", response)

# token = JWT.token("ef59a21eeff65e8ab858f5994039992fc9bed5b9001418aba8276a06fd17616b", "2Jzgaj8qeimMDMbYP1vHq8ZL9suWUs5Ujt6QonPFjK81")
# response = api.get_state_transactions_by_asset_id("fda4888a4556dda351fa9159e3ff0b5b0089399e12c90df5f901a5c0ffb3254b", token)
# if "error" in response:
#     print(f"Error: {response['error']}, Details: {response.get('details', 'No details')}")
# else:
#     print("transactions: ", response)

# token = JWT.token("ef59a21eeff65e8ab858f5994039992fc9bed5b9001418aba8276a06fd17616b", "2Jzgaj8qeimMDMbYP1vHq8ZL9suWUs5Ujt6QonPFjK81")
# response = api.get_state_transactions_by_context_id("671bfcf905500aac054dac10a846bcd2630a0e69b9efc9b6f4dcac456524cf49", token)
# if "error" in response:
#     print(f"Error: {response['error']}, Details: {response.get('details', 'No details')}")
# else:
#     print("transactions: ", response)

# token = JWT.token("ef59a21eeff65e8ab858f5994039992fc9bed5b9001418aba8276a06fd17616b", "2Jzgaj8qeimMDMbYP1vHq8ZL9suWUs5Ujt6QonPFjK81")
# response = api.get_state_transactions_by_parent_id("fda4888a4556dda351fa9159e3ff0b5b0089399e12c90df5f901a5c0ffb3254b", token)
# if "error" in response:
#     print(f"Error: {response['error']}, Details: {response.get('details', 'No details')}")
# else:
#     print("transactions: ", response)

# token = JWT.token("ef59a21eeff65e8ab858f5994039992fc9bed5b9001418aba8276a06fd17616b", "2Jzgaj8qeimMDMbYP1vHq8ZL9suWUs5Ujt6QonPFjK81")
# response = api.query_state_transactions([ { "data.number": { "$gt": 0.5 } } ], token)
# if "error" in response:
#     print(f"Error: {response['error']}, Details: {response.get('details', 'No details')}")
# else:
#     print("transactions: ", response)

# token = JWT.token("ef59a21eeff65e8ab858f5994039992fc9bed5b9001418aba8276a06fd17616b", "2Jzgaj8qeimMDMbYP1vHq8ZL9suWUs5Ujt6QonPFjK81")
# response = api.search_state_transactions("Test", token)
# if "error" in response:
#     print(f"Error: {response['error']}, Details: {response.get('details', 'No details')}")
# else:
#     print("transactions: ", response)

# BigchainDB only
# token = JWT.token("ef59a21eeff65e8ab858f5994039992fc9bed5b9001418aba8276a06fd17616b", "2Jzgaj8qeimMDMbYP1vHq8ZL9suWUs5Ujt6QonPFjK81")
# fields = [ "data.data_number", "metadata.metadata_number" ]
# index_transaction = Transaction.make_create_index_transaction(fields, "ef59a21eeff65e8ab858f5994039992fc9bed5b9001418aba8276a06fd17616b", "CHhjm6LesJE3BBNsAD8N1cQh5AuHpte4ry6UrTeiyp3L")
# signed_index_transaction = Transaction.sign_transaction(index_transaction, "2Jzgaj8qeimMDMbYP1vHq8ZL9suWUs5Ujt6QonPFjK81")
# response = api.put_index_transaction(signed_index_transaction, token)
# if "error" in response:
#     print(f"Error: {response['error']}, Details: {response.get('details', 'No details')}")
# else:
#     print("indexId: ", response)

# BigchainDB only
# token = JWT.token("ef59a21eeff65e8ab858f5994039992fc9bed5b9001418aba8276a06fd17616b", "2Jzgaj8qeimMDMbYP1vHq8ZL9suWUs5Ujt6QonPFjK81")
# index_transaction = Transaction.make_update_index_transaction("fb39d4c2d497c600b259f234e854625b48ff53ed5e5f399de212567999e2f0ee", "fb39d4c2d497c600b259f234e854625b48ff53ed5e5f399de212567999e2f0ee", "drop", "ef59a21eeff65e8ab858f5994039992fc9bed5b9001418aba8276a06fd17616b", "CHhjm6LesJE3BBNsAD8N1cQh5AuHpte4ry6UrTeiyp3L")
# signed_index_transaction = Transaction.sign_transaction(index_transaction, "2Jzgaj8qeimMDMbYP1vHq8ZL9suWUs5Ujt6QonPFjK81")
# response = api.put_index_transaction(signed_index_transaction, token)
# if "error" in response:
#     print(f"Error: {response['error']}, Details: {response.get('details', 'No details')}")
# else:
#     print("id: ", response)

# BigchainDB only
# token = JWT.token("ef59a21eeff65e8ab858f5994039992fc9bed5b9001418aba8276a06fd17616b", "2Jzgaj8qeimMDMbYP1vHq8ZL9suWUs5Ujt6QonPFjK81")
# response = api.get_index_transaction("fb39d4c2d497c600b259f234e854625b48ff53ed5e5f399de212567999e2f0ee", token)
# if "error" in response:
#     print(f"Error: {response['error']}, Details: {response.get('details', 'No details')}")
# else:
#     print("index: ", response)

# BigchainDB only
# token = JWT.token("ef59a21eeff65e8ab858f5994039992fc9bed5b9001418aba8276a06fd17616b", "2Jzgaj8qeimMDMbYP1vHq8ZL9suWUs5Ujt6QonPFjK81")
# response = api.get_index_transactions(token)
# if "error" in response:
#     print(f"Error: {response['error']}, Details: {response.get('details', 'No details')}")
# else:
#     print("indexes: ", response)

# BigchainDB only
# token = JWT.token("ef59a21eeff65e8ab858f5994039992fc9bed5b9001418aba8276a06fd17616b", "2Jzgaj8qeimMDMbYP1vHq8ZL9suWUs5Ujt6QonPFjK81")
# response = api.get_state_index_transaction("fb39d4c2d497c600b259f234e854625b48ff53ed5e5f399de212567999e2f0ee", token)
# if "error" in response:
#     print(f"Error: {response['error']}, Details: {response.get('details', 'No details')}")
# else:
#     print("index: ", response)

# BigchainDB only
# token = JWT.token("ef59a21eeff65e8ab858f5994039992fc9bed5b9001418aba8276a06fd17616b", "2Jzgaj8qeimMDMbYP1vHq8ZL9suWUs5Ujt6QonPFjK81")
# response = api.get_state_index_transactions(token)
# if "error" in response:
#     print(f"Error: {response['error']}, Details: {response.get('details', 'No details')}")
# else:
#     print("indexes: ", response)
