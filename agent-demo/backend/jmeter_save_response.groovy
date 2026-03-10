import groovy.json.*
def response = prev.getResponseDataAsString()
def file = new File("l1_responses.jsonl")
file.append(response + "\n", "UTF-8")
