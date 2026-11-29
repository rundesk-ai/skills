# slugger

Turn titles into URL slugs.

```sh
slugger "Crème Brûlée, Explained"     # creme-brulee-explained
printf 'One\nTwo Words\n' | slugger   # one, then two-words
```

## Install

```sh
npm install slugger@1.3.2
```

## Develop

```sh
npm test         # the suite, against src/
npm run build    # writes dist/, which is what the package ships
```
