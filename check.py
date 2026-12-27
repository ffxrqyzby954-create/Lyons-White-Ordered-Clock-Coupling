"""Finite checks for Clocks.tex. Run with Python 3.10 or later."""
from math import exp, isclose, fsum

def trial(lam,p,e,t):
    assert 0<e<=min(.1,p/4)
    r=1+e
    B=2+e*lam
    w=lambda x:e*(2-lam+r*lam*exp(-B*x))/B
    z=lambda x:exp(-lam*x)*(1+w(x))/r
    # Simpson integration of both terms of the selection equation.
    def mass(x):
        return r*lam*z(x)/(1+w(x))*(1+w(x)*exp(-2*(t-x)))
    n=1200
    val=t/(3*n)*fsum((1 if i in (0,n) else 4 if i%2 else 2)*mass(i*t/n)
                        for i in range(n+1))
    assert isclose(1-val,z(t),abs_tol=2e-9)
    eta=1+w(t)
    assert isclose(r*lam*z(t)/eta,lam*exp(-lam*t))
    assert isclose((p*eta-w(t))+(1-p)*eta,1)
    for i in range(601):
        u=i/50
        a=p*eta*r*exp(-r*u)-2*w(t)*exp(-2*u)
        assert -1e-14<=a<=p*exp(-u)+1e-14
        assert exp(-u)-p*eta*exp(-r*u)+w(t)*exp(-2*u)+1e-14 >= (1-p)*eta*exp(-r*u)

if __name__=='__main__':
    n=0
    for rate in (.01,.25,.5,.9,1.):
        for prob in (.001,.1,.25,.4,.5):
            for delta in (prob/1000,min(.1,prob/4)):
                for t in (0,.1,.8,2.,5.,9.):
                    trial(rate,prob,delta,t)
                    n+=1
    print(n,'renewal tests and',601*n,'density and tail tests passed')
