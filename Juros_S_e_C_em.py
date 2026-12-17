while True:
  mod = input('simples ou composto? :').upper()
  
  if mod == 'SIMPLES':
    while True:
      
      c = float(input('Capital :').replace(',', '.'))
      i = float(input('Juros 0.01 = 1% :').replace(',', '.'))
      unidade = input('Tempo em (M)eses, (A)nos ou (D)ias: ').upper()

      t = int(input('Digite o tempo: '))

      if unidade == 'A':
        t = t * 12

      elif unidade == 'D':
        t = t / 30

      elif unidade == 'M':
        t = t

      else:
          print('Unidade inválida')
          continue
      j = c * i * t
      m = c + j

      print(f"Montante: R$ {m:.2f}")
      print(f"Juros: R$ {j:.2f}")

      print('1 - voltar para seleção')
      print('2 - continuar no simples')
      print('3 - sair')
      
      conti = input('1, 2 ou 3 :')

      if conti == '1':
        break

      elif conti == '2':
        continue

      elif conti == '3':
        exit()
      else:
          print('Invalido')
          continue

      
  elif mod == 'COMPOSTO':
    while True:
      
      c = float(input('Capital :').replace(',', '.'))
      i = float(input('Juros 0.01 = 1% :').replace(',', '.'))
      unidade = input('Tempo em (M)eses, (A)nos ou (D)ias: ').upper()
      
      t = int(input('Digite o tempo: '))
      
      if unidade == 'A':
        t = t * 12
      
      elif unidade == 'D':
        t = t / 30
      
      elif unidade == 'M':
        t = t
      
      else:
        print('Unidade inválida')
        continue
      
      m = c * ( 1 + i ) ** t
      j = m - c

      print(f"Montante: R$ {m:.2f}")
      print(f"Juros: R$ {j:.2f}")

      print('1 - voltar para seleção')
      print('2 - continuar no composto')
      print('3 - sair')
      
      conti = input('1, 2 ou 3 :')

      if conti == '1':
        break

      elif conti == '2':
        continue

      elif conti == '3':
        exit()
      else:
          print('Invalido')
          continue


  else:
    print('Modo invalido')
    continue
