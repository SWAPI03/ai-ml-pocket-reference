def E(c, t, s, k='', w='', h='', u='', x='', q='', a='', p='', an='', m='', d=''):
    """Define one concept card. Empty fields are left out of the app.

    c   subject id: ml, stats, dl, cv, nlp, gen, ops, git or cmd
    t   title (also the key for its real-life example in examples_*.py)
    s   one-line summary shown on the closed card
    k   extra search keywords
    w   what it is, in plain words
    an  analogy ("Think of it like")
    h   how it works
    u   where it's used (for Git: when you'd use it)
    x   code or command example
    m   memory hook ("Remember it as")
    q   interview question, with its model answer in a
    p   pitfall ("Watch out")
    d   id of a diagram drawn by the app (for example 'gitmap')
    """
    d_ = dict(c=c, t=t, s=s, k=k, w=w, an=an, h=h, u=u, x=x.strip('\n'), m=m, q=q, a=a, p=p, d=d)
    return {key: val for key, val in d_.items() if val}
