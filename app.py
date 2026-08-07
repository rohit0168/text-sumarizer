from fastapi import FastAPI,Request
from pydantic import BaseModel
from transformers import T5ForConditionalGeneration,T5Tokenizer
import torch
import re
from fastapi.templating import Jinja2Templates #ui part
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles 

#intialize our fastapi application
app=FastAPI(title="Text Summarizer APP",description="text summarization using T5",version="1.0")

#load our model and tokenizer
model=T5ForConditionalGeneration.from_pretrained(".")
tokenizer=T5Tokenizer.from_pretrained(".")

#device
if torch.backends.mps.is_available():
    device=torch.device("mps")
elif torch.cuda.is_available(): 
    device=torch.device("cuda")
else:    
    device=torch.device("cpu")   
model.to(device)    

#templating
templates=Jinja2Templates(directory=".")

#input schema
class DialogueInput(BaseModel):
    dialogue: str

def clean_data(text):
    text=re.sub(r"\r\r\n"," ",text) #lines replace
    text=re.sub(r"\s+"," ",text)#removing extra spaces
    text=re.sub(r"<.*?>"," ",text)#removing tml tags
    text.strip().lower()
    return text   

def summarize_dialouge(dialogue : str) -> str:
    dialogue=clean_data(dialogue)#clean
    #tokenize
    inputs=tokenizer(
        dialogue,
        padding="max_length",
        max_length=512,
        truncation=True,
        return_tensors="pt"
        
    ).to(device)

    #genrate the summary=> token ids
    model.to(device)
    targets=model.generate(
        input_ids=inputs["input_ids"],
        attention_mask=inputs["attention_mask"],
        max_length=150,
        num_beams=4,
        early_stopping=True
    )
    
    #token ids convert to summary =>decode
    summary=tokenizer.decode(targets[0],skip_special_tokens=True)#eos
    return summary

#api Endpoints
@app.post("/summarize/")
async def summarize(dialogue_input:DialogueInput):
   summary=summarize_dialouge(dialogue_input.dialogue)
   return {"summary":summary}

@app.get("/",response_class=HTMLResponse)
async def home(request:Request):
    #return templates.TemplateResponse("index.html",context={"request":request})
    return templates.TemplateResponse(
    request=request,
    name="index.html"
)
