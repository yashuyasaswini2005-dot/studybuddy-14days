from studybuddy.chains import study_chain

result = study_chain.invoke({
    "topic": "Python functions",
    "level": "college"
})

print(result)