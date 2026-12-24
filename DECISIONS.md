# Schema
Enforced proper data structures to be a valid input

# test
tested using pytest,for incorrect datatype api return error 422 which is better than soft fail (response 200 with error message). That helps the app to catch the error early before moving forward and later detecting error

