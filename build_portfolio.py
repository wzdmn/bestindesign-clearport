#!/usr/bin/env python3
"""ClearPort portfolio — vector PDF generated with matplotlib (A4 landscape)."""
import textwrap
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.patches import FancyBboxPatch, Circle, FancyArrowPatch, Rectangle
from matplotlib import font_manager as fm
import numpy as np, os

for p in ["/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf",
          "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf",
          "/usr/share/fonts/truetype/noto/NotoSans-Medium.ttf",
          "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc",
          "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc",
          "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]:
    if os.path.exists(p): fm.fontManager.addfont(p)
plt.rcParams["font.family"] = ["Noto Sans","Noto Sans CJK JP","DejaVu Sans"]
plt.rcParams["axes.unicode_minus"]=False

NAVY="#0F2A3D"; TEAL="#0E9A8B"; TEALD="#07776A"; AMBER="#F2A93B"; CORAL="#E85D4A"
CREAM="#F7F3EC"; CARD="#FFFFFF"; SLATE="#43566B"; MIST="#E3EDEA"; LINE="#CBD8D4"; INK="#16232E"
W,H=11.69,8.27  # A4 landscape inches
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),"ClearPort-Best-in-Design-2027-Portfolio.pdf")
page_no=[0]

def new(bg=CREAM):
    fig=plt.figure(figsize=(W,H),dpi=200)
    ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,1169); ax.set_ylim(0,827); ax.axis("off")
    ax.add_patch(Rectangle((0,0),1169,827,color=bg,zorder=0))
    page_no[0]+=1
    return fig,ax

def footer(ax,dark=False):
    c="#9FB3C2" if dark else "#8A99A8"
    ax.text(56,34,"CLEARPORT  ·  SERVICE DESIGN  ·  BEST IN DESIGN 2027",fontsize=7.5,color=c,weight="bold")
    ax.text(1113,34,f"{page_no[0]:02d}",fontsize=9,color=c,weight="bold",ha="right")

def header(ax,kicker,title,sub=None):
    ax.add_patch(Rectangle((56,742),46,6,color=TEAL))
    ax.text(56,714,kicker,fontsize=10,color=TEALD,weight="bold")
    ax.text(56,668,title,fontsize=27,color=NAVY,weight="bold",va="top")
    if sub: ax.text(56,622,sub,fontsize=12.5,color=SLATE,va="top")
    footer(ax)

def box(ax,x,y,w,h,fc=CARD,ec=LINE,r=14,lw=1.2,z=2):
    p=FancyBboxPatch((x,y),w,h,boxstyle=f"round,pad=0,rounding_size={r}",fc=fc,ec=ec,lw=lw,zorder=z)
    ax.add_patch(p); return p

def txt(ax,x,y,s,size=11,color=INK,weight="normal",ha="left",va="top",lh=1.45,z=8,wrap=None):
    if wrap: s="\n".join(textwrap.fill(p,wrap) if p else "" for p in s.split("\n"))
    ax.text(x,y,s,fontsize=size,color=color,weight=weight,ha=ha,va=va,linespacing=lh,zorder=z)

def chip(ax,x,y,label,fc,color="white",size=9):
    w=26+len(label)*size*0.78
    box(ax,x,y,w,30,fc=fc,ec=fc,r=15,z=4)
    txt(ax,x+w/2,y+15,label,size=size,color=color,weight="bold",ha="center",va="center")
    return w

def arrow(ax,x1,y1,x2,y2,color=TEAL,lw=2.2,style="-|>",rad=0):
    ax.add_patch(FancyArrowPatch((x1,y1),(x2,y2),arrowstyle=style,mutation_scale=16,
                 color=color,lw=lw,connectionstyle=f"arc3,rad={rad}",zorder=3,shrinkA=2,shrinkB=2))

def dot(ax,x,y,r,fc,ec="white"):
    ax.add_patch(Circle((x,y),r,fc=fc,ec=ec,lw=2,zorder=6))

pdf=PdfPages(OUT)

# ---------- 1 COVER ----------
fig,ax=new(NAVY)
# route arc decoration
t=np.linspace(0,1,200); xs=620+520*t; ys=180+430*np.sin(np.pi*t)**1.2
ax.plot(xs,ys,color=TEAL,lw=3,alpha=.9,zorder=1)
ax.plot(xs,ys-26,color=AMBER,lw=2,ls=(0,(2,5)),alpha=.9,zorder=1)
for i,(x,y) in enumerate([(650,205),(880,585),(1120,215)]):
    dot(ax,x,y,13,[AMBER,TEAL,CORAL][i],NAVY)
    ax.text(x,y,"✓" if i==2 else "!",fontsize=11,color=NAVY,weight="bold",ha="center",va="center",zorder=7)
for x,y,s in [(650,150,"ORDER"),(880,630,"CUSTOMS HOLD"),(1120,150,"DELIVERED")]:
    txt(ax,x,y,s,size=9,color="#BFD2DE",weight="bold",ha="center")
chip(ax,70,690,"SERVICE DESIGN  ·  BEST IN DESIGN 2027",TEAL,size=10)
txt(ax,70,650,"ClearPort",size=74,color="white",weight="bold")
txt(ax,74,548,"A calmer cross-border\nparcel exception service",size=30,color="#DCE9F0",lh=1.25)
txt(ax,74,438,"When a parcel stops at the border, people should not be left\nin the dark. ClearPort turns a customs hold into one clear,\nguided, bilingual next step — in under three minutes.",size=14,color="#AFC6D4",lh=1.55)
box(ax,74,250,470,92,fc="#16374E",ec="#2A4E68",r=16)
txt(ax,100,318,"THE PROMISE",size=9,color=AMBER,weight="bold")
txt(ax,100,292,"“Your parcel needs one document.\nHere is exactly which one, why, and by when.”",size=15,color="white",weight="bold",lh=1.4)
txt(ax,74,190,"Individual entry  ·  China  ·  Project created 2026",size=11,color="#8FA9BA")
txt(ax,74,158,"All interface screens, diagrams and figures in this portfolio are\noriginal design work. Impact numbers are labelled design targets.",size=10,color="#8FA9BA",lh=1.5)
footer(ax,dark=True); pdf.savefig(fig); plt.close(fig)

# ---------- 2 PROBLEM ----------
fig,ax=new(); header(ax,"01  ·  THE PROBLEM","The parcel stops. The information stops too.",
    "Cross-border exceptions are routine for logistics — and bewildering for the person waiting at home.")
cards=[
 ("“Held by customs”","A status code with no reason,\nno owner and no next step.\nThe recipient guesses, then\nmessages support.",CORAL),
 ("The wrong document","People upload an invoice\nwhen an ID copy is needed,\nor a photo when a signed\ndeclaration is required.\nEach loop adds days.",AMBER),
 ("Two languages, no bridge","Carrier, broker and recipient\nspeak different languages —\nliterally and professionally.\nJargon replaces guidance.",TEAL),
 ("Silence, then return","Miss the deadline and the\nparcel is returned or destroyed.\nThe first clear message is\nthe one that says it is gone.",NAVY),
]
for i,(t,b,c) in enumerate(cards):
    x=56+i*272
    box(ax,x,300,248,270); ax.add_patch(Rectangle((x,552),248,18,color=c,zorder=3))
    txt(ax,x+24,528,t,size=16,color=NAVY,weight="bold",wrap=20)
    txt(ax,x+24,468,b,size=11.5,color=SLATE,lh=1.55)
box(ax,56,120,1057,140,fc=NAVY,ec=NAVY,r=18)
txt(ax,92,240,"DESIGN INSIGHT",size=10,color=AMBER,weight="bold")
txt(ax,92,212,"An exception is not a tracking problem.\nIt is a decision problem: what is needed,\nfrom whom, by when — and what is next.",size=19,color="white",weight="bold",lh=1.4)
txt(ax,880,212,"ClearPort designs\nthat decision.",size=15,color=TEAL,weight="bold",lh=1.4)
pdf.savefig(fig); plt.close(fig)

# ---------- 3 STAKEHOLDERS ----------
fig,ax=new(); header(ax,"02  ·  PEOPLE & STAKEHOLDERS","One parcel, six actors, one shared picture",
    "ClearPort gives every actor the same exception record — each sees only the actions that are theirs.")
# centre
dot(ax,584,330,86,NAVY); txt(ax,584,356,"CLEARPORT",size=15,color="white",weight="bold",ha="center")
txt(ax,584,322,"exception\nrecord",size=11,color="#BFD2DE",ha="center",lh=1.3)
actors=[
 (250,470,"Recipient","Uploads one document;\nsees deadline & outcome",TEAL),
 (918,470,"Sender / seller","Confirms contents &\nvalue at source",AMBER),
 (250,180,"Carrier","Emits hold event;\nkeeps custody visible",CORAL),
 (918,180,"Customs broker","Validates documents;\nfiles the declaration",NAVY),
 (584,545,"Customs authority","Sets the requirement;\nreleases or refuses","#7A6AAE"),
 (584,105,"Support agent","Sees the same timeline;\nno re-asking for facts",TEALD),
]
for x,y,t,b,c in actors:
    arrow(ax,584,330,x,y,color=LINE,lw=2,style="-")
    box(ax,x-128,y-52,256,104); dot(ax,x-92,y+22,15,c)
    txt(ax,x-64,y+34,t,size=13.5,color=NAVY,weight="bold")
    txt(ax,x-92,y-2,b,size=10.5,color=SLATE,lh=1.4)
pdf.savefig(fig); plt.close(fig)

# ---------- 4 JOURNEY ----------
fig,ax=new(); header(ax,"03  ·  USER JOURNEY","From checkout to doorstep — with the dip designed out",
    "Emotional curve of a recipient whose parcel is held. The red dip is today; teal is the ClearPort journey.")
stages=["Order\nplaced","Shipped &\ntracked","Customs\nhold","Guided\nresolution","Released &\nout for delivery","Signed &\nclosed"]
xs=np.linspace(130,1040,6)
today=[0.72,0.66,0.16,0.30,0.68,0.86]; clear=[0.74,0.70,0.46,0.62,0.80,0.92]
base,top=210,520
for gy in np.linspace(base,top,4):
    ax.plot([90,1080],[gy,gy],color=LINE,lw=1,ls=(0,(3,5)),zorder=1)
def curve(vals,color,label,dy):
    ys=base+np.array(vals)*(top-base)
    tt=np.linspace(0,1,300)
    from scipy.interpolate import PchipInterpolator
    yy=PchipInterpolator(xs,ys)(np.linspace(xs[0],xs[-1],300))
    ax.plot(np.linspace(xs[0],xs[-1],300),yy,color=color,lw=3.5,zorder=3)
    for x,y in zip(xs,ys): dot(ax,x,y,9,color)
    txt(ax,xs[-1]-6,ys[-1]+dy+14,label,size=10,color=color,weight="bold",va="center",ha="right")
try:
    curve(today,CORAL,"TODAY",-34); curve(clear,TEALD,"CLEARPORT",10)
except Exception:
    for vals,color in [(today,CORAL),(clear,TEALD)]:
        ys=base+np.array(vals)*(top-base); ax.plot(xs,ys,color=color,lw=3.5)
        for x,y in zip(xs,ys): dot(ax,x,y,9,color)
notes=["Clear ETA +\nduties preview","Live milestones,\nplain language","“One document\nneeded” card","3-minute wizard,\nvalidated upload","Release notice +\nnew delivery date","Receipt, duties\nsummary, feedback"]
for x,s,b in zip(xs,stages,notes):
    txt(ax,x,168,s,size=11.5,color=NAVY,weight="bold",ha="center",lh=1.3)
    txt(ax,x,102,b,size=9.5,color=SLATE,ha="center",lh=1.35)
txt(ax,90,548,"CONFIDENCE →",size=9,color=SLATE,weight="bold")
pdf.savefig(fig); plt.close(fig)

# ---------- 5 BLUEPRINT ----------
fig,ax=new(); header(ax,"04  ·  SERVICE BLUEPRINT","Frontstage calm, backstage choreography",
    "Each customer-visible moment is backed by an owned, timed operational step — nothing waits in an inbox.")
cols=["1 · DETECT","2 · EXPLAIN","3 · COLLECT","4 · VALIDATE","5 · RELEASE"]
rows=[
 ("CUSTOMER\nACTIONS",["Receives alert","Reads one card","Uploads document","Sees “accepted”","Gets new ETA"],TEAL),
 ("FRONTSTAGE\n(touchpoints)",["Push + email + SMS","Exception card","Guided wizard","Live status page","Delivery notice"],TEALD),
 ("BACKSTAGE\n(operations)",["Hold event ingested","Reason code mapped\nto plain language","OCR + format check","Broker review queue\n(SLA 4 working hrs)","Carrier re-dispatch"],NAVY),
 ("SUPPORT\nPROCESSES",["Carrier API /\nEDI feed","Bilingual content\nlibrary","Secure document\nvault","Customs filing\nsystem","Returns prevention\n& refund rules"],AMBER),
]
x0,y0,cw,rh=250,110,172,104
for j,c in enumerate(cols):
    box(ax,x0+j*cw+4,548,cw-8,44,fc=NAVY,ec=NAVY,r=10)
    txt(ax,x0+j*cw+cw/2,570,c,size=11,color="white",weight="bold",ha="center",va="center")
for i,(label,cells,color) in enumerate(rows):
    y=548-(i+1)*rh
    box(ax,56,y+4,182,rh-8,fc=MIST,ec=MIST,r=10)
    txt(ax,74,y+rh-24,label,size=10.5,color=NAVY,weight="bold",lh=1.35)
    ax.plot([56,1113],[y+rh-2,y+rh-2],color=color,lw=2.5 if i<2 else 1.2,ls="-" if i<2 else (0,(5,4)),zorder=2)
    for j,cell in enumerate(cells):
        box(ax,x0+j*cw+4,y+4,cw-8,rh-8)
        txt(ax,x0+j*cw+16,y+rh-26,cell,size=10.5,color=INK,lh=1.4)
txt(ax,56,84,"—  line of interaction        - -  line of visibility        Every backstage step has an owner and a service-level timer shown to the customer as a promise, not a code.",size=10,color=SLATE)
pdf.savefig(fig); plt.close(fig)

# ---------- 6 TOUCHPOINT CARD ----------
fig,ax=new(); header(ax,"05  ·  TOUCHPOINT 1 — EXCEPTION CARD","The notification that answers five questions",
    "What happened · why · what I must do · by when · what happens next. No status codes, no jargon.")
# phone
box(ax,110,90,330,480,fc=NAVY,ec=NAVY,r=34)
box(ax,128,108,294,444,fc="white",ec="white",r=24)
txt(ax,152,528,"ClearPort",size=13,color=NAVY,weight="bold"); chip(ax,318,500,"EN / 中文",MIST,color=NAVY,size=8.5)
box(ax,152,352,246,132,fc="#FFF4E0",ec=AMBER,r=16)
txt(ax,172,462,"!  One document needed",size=12,color=NAVY,weight="bold")
txt(ax,172,428,"Customs needs a copy of\nyour ID to release parcel\nCP-4821. A routine check.",size=11,color=SLATE,lh=1.45)
txt(ax,172,368,"Due by Fri 20 Jun, 18:00",size=11,color=CORAL,weight="bold")
for i,(s,done) in enumerate([("Parcel arrived in destination country",1),("Identity check requested",1),("Document received",0),("Released for delivery",0)]):
    y=318-i*34; dot(ax,166,y,8,TEAL if done else "white",TEAL)
    if done: txt(ax,166,y,"✓",size=8,color="white",weight="bold",ha="center",va="center")
    txt(ax,186,y+6,s,size=10,color=INK if done else SLATE)
box(ax,152,150,246,48,fc=TEAL,ec=TEAL,r=14)
txt(ax,275,174,"Upload document  →",size=13,color="white",weight="bold",ha="center",va="center")
txt(ax,275,128,"Takes about 3 minutes · Why is this needed?",size=9,color=SLATE,ha="center")
# annotations
ann=[("Plain-language reason","“Identity check” replaces\n“HOLD – KYC PENDING”."),
     ("One action, one deadline","A single button and a real\ncalendar date, in local time."),
     ("Progress you can see","Four milestones; the current\none is never a mystery."),
     ("Trust at the doubt","Why the document is needed,\nhow it is stored, when deleted.")]
for i,(t,b) in enumerate(ann):
    x=540+(i%2)*300; y=430-(i//2)*190
    dot(ax,x,y+58,16,[TEAL,AMBER,CORAL,NAVY][i]); txt(ax,x,y+58,str(i+1),size=11,color="white",weight="bold",ha="center",va="center")
    txt(ax,x+30,y+72,t,size=14,color=NAVY,weight="bold",wrap=26)
    txt(ax,x+30,y+22,b,size=11,color=SLATE,lh=1.45)
pdf.savefig(fig); plt.close(fig)

# ---------- 7 WIZARD + SCRIPTS ----------
fig,ax=new(); header(ax,"06  ·  TOUCHPOINT 2 — DOCUMENT WIZARD & BILINGUAL SCRIPTS","Right document, first time",
    "The wizard validates before submission, so the broker receives a usable file — not a fourth attempt.")
steps=[("1","Choose","ID card /\npassport /\ninvoice"),("2","Photograph","Frame guide +\nglare & blur\ncheck"),("3","Confirm","OCR reads name\n& number;\nyou approve"),("4","Submit","Encrypted;\nreceipt with\nreference no.")]
for i,(n,t,b) in enumerate(steps):
    x=56+i*188
    box(ax,x,380,168,190); dot(ax,x+34,532,19,TEAL); txt(ax,x+34,532,n,size=13,color="white",weight="bold",ha="center",va="center")
    txt(ax,x+24,492,t,size=15,color=NAVY,weight="bold"); txt(ax,x+24,458,b,size=11,color=SLATE,lh=1.45)
    if i<3: arrow(ax,x+170,475,x+186,475)
box(ax,56,110,520,230,fc=MIST,ec=MIST,r=16)
txt(ax,84,312,"SCRIPT — ENGLISH",size=10,color=TEALD,weight="bold")
txt(ax,84,282,"“Good news: your parcel is safe and\nwaiting at customs. We need one photo\nof your ID to release it. It takes about\nthree minutes, and we will confirm\nwithin four working hours.”",size=13,color=INK,lh=1.5)
box(ax,606,110,507,230,fc=NAVY,ec=NAVY,r=16)
txt(ax,634,312,"话术 — 中文（同义，非直译腔）",size=10,color=AMBER,weight="bold")
txt(ax,634,282,"“您的包裹已安全抵达海关，只差一张\n身份证照片即可放行。上传约需三分钟，\n我们会在四个工作小时内确认结果，\n并第一时间通知您新的派送日期。”",size=13,color="white",lh=1.55)
txt(ax,830,600,"Same facts, same warmth,\nboth languages — reviewed\nby native speakers, never\nmachine-translated raw.",size=12,color=SLATE,lh=1.5)
pdf.savefig(fig); plt.close(fig)

# ---------- 8 PROGRESS UI ----------
fig,ax=new(); header(ax,"07  ·  TOUCHPOINT 3 — PROGRESS, MADE VISIBLE","A timeline a grandparent can read",
    "Desktop exception page: custody, deadline countdown and the next promised update — always on screen.")
box(ax,90,110,820,470,fc="white",ec=LINE,r=18)
ax.add_patch(Rectangle((90,528),820,52,color=NAVY,zorder=3))
for i,c in enumerate([CORAL,AMBER,TEAL]): dot(ax,122+i*26,554,8,c,NAVY)
txt(ax,220,566,"clearport.example/track/CP-4821",size=11,color="#BFD2DE",va="center")
txt(ax,130,508,"Parcel CP-4821 — waiting for one document",size=17,color=NAVY,weight="bold")
chip(ax,700,478,"DUE IN 2 DAYS 4 HRS",CORAL,size=9.5)
# timeline
tl=[("Ordered","12 Jun",1),("Shipped","13 Jun",1),("Customs hold","16 Jun",1),("Document","you are here",2),("Released","est. 21 Jun",0),("Delivered","est. 23 Jun",0)]
ax.plot([160,850],[408,408],color=LINE,lw=4,zorder=2,solid_capstyle="round")
ax.plot([160,574],[408,408],color=TEAL,lw=4,zorder=3,solid_capstyle="round")
for i,(t,d,s) in enumerate(tl):
    x=160+i*138
    dot(ax,x,408,17,TEAL if s==1 else (AMBER if s==2 else "white"),TEAL if s!=2 else AMBER)
    txt(ax,x,408,"✓" if s==1 else ("!" if s==2 else ""),size=11,color="white" if s else SLATE,weight="bold",ha="center",va="center")
    txt(ax,x,376,t,size=11,color=NAVY,weight="bold",ha="center")
    txt(ax,x,352,d,size=9.5,color=CORAL if s==2 else SLATE,ha="center",weight="bold" if s==2 else "normal")
box(ax,130,180,360,130,fc="#FFF4E0",ec=AMBER,r=14)
txt(ax,154,288,"What we need from you",size=13,color=NAVY,weight="bold")
txt(ax,154,260,"One ID photo, deleted 30 days\nafter delivery.",size=11,color=SLATE,lh=1.45)
box(ax,154,192,200,38,fc=TEAL,ec=TEAL,r=12); txt(ax,254,211,"Upload now",size=12,color="white",weight="bold",ha="center",va="center")
box(ax,520,180,350,130,fc=MIST,ec=MIST,r=14)
txt(ax,544,288,"What happens next",size=13,color=NAVY,weight="bold")
txt(ax,544,256,"Broker confirms within 4 working\nhours. Next update by tomorrow\n09:00 — even if nothing changes.",size=11,color=SLATE,lh=1.45)
for i,(t,b) in enumerate([("No dead ends","Every state names\nthe next update time."),
                          ("Countdowns","Deadline in days and\nhours, local timezone."),
                          ("Custody is visible","Who physically holds\nthe parcel, right now.")]):
    y=500-i*150
    txt(ax,950,y,t,size=14,color=NAVY,weight="bold",wrap=18)
    txt(ax,950,y-30,b,size=11,color=SLATE,lh=1.45)
pdf.savefig(fig); plt.close(fig)

# ---------- 9 IMPACT ----------
fig,ax=new(); header(ax,"08  ·  IMPACT — DESIGN TARGETS","What “calmer” would look like in numbers",
    "Targets for a first pilot, set from service-design reasoning. Synthetic estimates — not measured results.")
metrics=[
 ("Median resolution time","72 h → 18 h","−75%",TEAL,"One guided upload instead of\nmulti-day email loops."),
 ("First-time-right documents","45% → 85%","+40 pts",AMBER,"Wizard validation before\nthe broker ever sees the file."),
 ("Avoidable support tickets","100 → 55 /1k","−45%",CORAL,"The card answers the five\nquestions tickets used to ask."),
 ("Parcels returned / destroyed","6.0% → 2.0%","−4 pts",NAVY,"Deadline countdowns +\nreminders at T-48h and T-12h."),
]
for i,(t,v,d,c,b) in enumerate(metrics):
    x=56+i*272
    box(ax,x,300,248,260); ax.add_patch(Rectangle((x,542),248,18,color=c,zorder=3))
    txt(ax,x+24,516,t,size=13,color=NAVY,weight="bold",wrap=22)
    txt(ax,x+24,452,v,size=21,color=c,weight="bold")
    chip(ax,x+24,392,d,c,size=10)
    txt(ax,x+24,368,b,size=11,color=SLATE,lh=1.5)
box(ax,56,120,1057,140,fc=MIST,ec=MIST,r=16)
txt(ax,92,228,"HOW WE WOULD KNOW",size=10,color=TEALD,weight="bold")
txt(ax,92,198,"8-week pilot with one carrier lane · A/B against current notifications · success = resolution time,\nfirst-time-right rate, ticket volume, return rate, and a one-question calm score after delivery.",size=13.5,color=INK,lh=1.55)
pdf.savefig(fig); plt.close(fig)

# ---------- 10 ACCESS + ROADMAP ----------
fig,ax=new(); header(ax,"09  ·  INCLUSION, TRUST & ROADMAP","Designed for everyone the parcel passes",
    "Accessibility and language are not a final polish — in an exception, they are the service.")
left=[("Readable by default","WCAG 2.2 AA contrast, 16px+ type,\nnever colour alone to signal urgency."),
      ("Works on any phone","Low-bandwidth pages, SMS fallback,\nno app install, no account needed."),
      ("Language as care","EN / 中文 at launch; plain-language\nglossary; native-speaker review."),
      ("Privacy with a date","Documents encrypted, access-logged,\nauto-deleted 30 days after delivery.")]
for i,(t,b) in enumerate(left):
    y=500-i*104
    dot(ax,84,y-8,13,[TEAL,AMBER,CORAL,NAVY][i]); txt(ax,84,y-8,"✓",size=10,color="white",weight="bold",ha="center",va="center")
    txt(ax,116,y+8,t,size=14.5,color=NAVY,weight="bold"); txt(ax,116,y-20,b,size=11,color=SLATE,lh=1.4)
box(ax,640,110,473,450,fc=NAVY,ec=NAVY,r=18)
txt(ax,680,522,"FROM CONCEPT TO PILOT",size=10,color=AMBER,weight="bold")
road=[("Weeks 1–2","Reason-code library +\nbilingual content design"),
      ("Weeks 3–5","Wizard + broker queue\nprototype, usability tests"),
      ("Weeks 6–8","One-lane pilot, A/B test,\ncalm-score measurement"),
      ("Then","More lanes, more languages,\nseller-side prevention")]
for i,(t,b) in enumerate(road):
    y=478-i*92
    txt(ax,680,y,t,size=12,color=TEAL,weight="bold"); txt(ax,800,y+4,b,size=12,color="white",lh=1.4)
    if i<3: ax.plot([680,1073],[y-58,y-58],color="#2A4E68",lw=1)
txt(ax,56,84,"ClearPort — because a held parcel should hold nobody hostage to uncertainty.   ·   AI use is disclosed honestly in the application form.",size=11,color=SLATE)
pdf.savefig(fig); plt.close(fig)

pdf.close()
print("WROTE",OUT,os.path.getsize(OUT),"bytes,",page_no[0],"pages")
