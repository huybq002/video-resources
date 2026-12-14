def run(app=.03,ret=.06,rate=.065,rent0=1800,rg=.03,yrs=30,price=300000,down=.2,close=.03,tax=.011,ins=1200,maint=.01,sell=.06):
    loan=price*(1-down); r=rate/12; n=360
    pay=loan*r/(1-(1+r)**-n)
    bal=loan; home=price; inv_r=price*down+price*close; inv_b=0
    rows={}
    for m in range(1,yrs*12+1):
        y=(m-1)//12
        interest=bal*r; prin=pay-interest
        if m==1: first=(interest,prin)
        bal-=prin
        if m%12==1 and m>1: home*=1+app
        own=pay+home*tax/12+ins*1.03**y/12+price*maint*1.03**y/12
        rent=rent0*(1+rg)**y
        d=own-rent
        inv_r=inv_r*(1+ret/12); inv_b=inv_b*(1+ret/12)
        if d>0: inv_r+=d
        else: inv_b+=-d
        if m%12==0:
            rows[m//12]=(home*(1-sell)-bal+inv_b, inv_r, own, rent, home, bal)
    be=next((y for y in sorted(rows) if rows[y][0]>rows[y][1]),None)
    return pay,first,rows,be
if __name__=='__main__':
    for nm,kw in [('base',{}),('app1',dict(app=.01)),('app5',dict(app=.05)),('ret8',dict(ret=.08)),('ret4',dict(ret=.04)),('rate4.5',dict(rate=.045))]:
        pay,first,rows,be=run(**kw); print(nm,'breakeven yr',be,'pay',round(pay),'first int/prin',[round(x) for x in first])
