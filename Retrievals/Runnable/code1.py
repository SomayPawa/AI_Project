import random

class naklillm :
    def __init__(self):
        print("llm created")
    
    def predict(self,prompt):
        response_list = (
            'delhi is the capital of india',
            'ipl is a cricket league',
            'Ai is stands for artificial intelligence'
        )
        
        return {
            'response': random.choice(response_list)
        }
        
llm = naklillm();

result = llm.predict('what is the capital of india');
print(result);

