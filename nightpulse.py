#!/usr/bin/env python3
"""Nightpulse • a terminal anime loop."""
import argparse
import base64
import math
import os
import random
import signal
import sys
import time
import zlib

DATA = (
    b"eNqNnEtvK12X1x3b5fjuOHYS24njE9s5KVdc99RbtisXqREDhFpqJghG9AAxa6Gmp4DEO4L+Fkxb0P0KtUBM+AKM"
    b"mfBReLtb/Ndae1ftsp3n6f08J/Et59Sv/uu+q/J3v/vzv/3LP/+7v/xPf/h//8/f/pf/+L//9Lfxb//zn/3Rf/jv"
    b"//Df/sU/+He/ffuTf/38p3+y/DdP/p9drP6q8vQ/K4v/UVn89e/nq795WP7+Yfk398vf4//Z0/+7X/6vWdSd/fvK"
    b"419XHv9bZf67ysPvKvO/qjzg//9auf+L3139+OP64z+vzv/ZxfyfVue7bnB3869m/ffb8b+8Gf3x1dU/6bTjRuOp"
    b"Yd3XGj9q1rRWn9asSa0+qdXw9e5i+C8uev/4ovuPLjp/UK1Pq/VJtX5XrY3vHx7mj7J+/PjxJIse6cf0dD6fL34s"
    b"5g/4tpgvHvFSo1arNQ5ZdtjXaPVCWl6v8brFcv0oCbav2yxOkuSTVkIr/Yy77YRf4uc+PvLBj+hDaRL68rE0/eTn"
    b"if/6ir/PjVM8Tj4+6MfcDb209ehvTuJ4NrzCGgyuzq3h/f3w4f4+5yNAY5X5ftCX+fzxB33wiZBAl2WM19v7oPOz"
    b"muD5fhDFbn4UOK405Uep32r9hl4RKBz/dpvwOzh6fPG2iSJUZyD2towTxzE+QR+JfX5hu/0kvOT9/aDo8PWUcjgE"
    b"48NZuiM+epf56IN9IGW8eoznemEYhL1ag/7hV8/zwojOcxbHCiTe+jEOx2m3mvolERDqRMUrcbYNzffxSkSEGyB9"
    b"vjNQEodbWZ5Ax2G4+5aPNfwGrwRI7y6Eb062uTPwdpnn+z7wehv+dz3PjwJ3s9l4+lgDZ+O/4ZvdajWTKC4QSAzf"
    b"4PPw40l5xd4Gp0pE8+lHQSzL5b+IRAyzq+HV+TWcG95X4nwqeaDmmz9AvFrmZbt95jFeA+p5md8Q43Rd348iHMNm"
    b"4wQ5RhsemX4Br9XaBFGJ7xWHyf7FJ8J73brHgCEIGVEgXVfxbTOx7Q8WMRyek28w0HzMZIr49KPMt0BogXpz2ONu"
    b"hpVlDYUHE3KBR+plmRvAbmLgvebywSydKI4Yr9Uias0TC6C/9VM5Vg8MbnxC6L4aa1usDw0I3wzDJUQ8gsx8pd7c"
    b"QCuFUkNAegN4DcFj8eByfDoFD9q5bF8x3M/1Ijk6u91qAzrsCB/U+nK0jfo4Dy6oJBalaQhfwwupRBmJOx+faeCf"
    b"gYNjumzchPeOk+p72dKEW1Ig+PH4bXghxOXSIMSnAEJ0sx2LR4D0ryK09Mj1wsyD9X1+knlmyhCB12p/iXVaLXoc"
    b"B1vvTRnkFnyRT1HSdb7iOOJ4KcqnYrYsTuJ5zhHdlp67nkRW4oOJhNn+wNFmONvv91mElx7LfE9n44vwCd6S8Bo5"
    b"Xg9nkayT8BI/Q/TA4SC66BQFPKtpBwG+N616E4Bwxa32zRRnYhsn7qv4rofnROjl+unUAVP2JFkoytct6wl/V0ZM"
    b"C0BxyJHPi3iFMxPvSMQT+/wBjv5yuVR09LW3fc38vcSWMA4C2OT7h71VwTMOum1QtbyUMK16vQ4+L/7adh1loKkL"
    b"vlj7l5t5rpIF6vmeCQij9TyXqTxaGQuIn9G5vrQEL5oNH4/CJx49npOPCPuE19d0PZbNdT6/GlCR43VM6n347R6i"
    b"CwngdyFa1eoEAWFWq8zX8YNN145VJve2bpq4uXcJABTEiYIzizgfOaafZUiHiMZxEuaMma8B3xFKDURkxjN8j4/f"
    b"mCfhGXSIMA3XxUn6rBHe1uG/FcfcavY2SNtx5HRaRHXpBR0WD4s8MPhyukpAlGyEUoqPzAn3JVm19Wk3pPSXveYv"
    b"f0DRDYcZXQVxoFF83gxJ//F0nXM/VC99yKXpAOZ5eM5m3iMnZFen5Xfqrc1rFiWp4FUsGzJaEjzbbURR2w+6HVt5"
    b"YEwx8JiPVuaTcwqJwH2IljFija+yAozFy9yN/NtJ4Yn44u2AN7ian2U7le/xsV/TC3QwHcjnkRW8oXAhp2A6xEmr"
    b"3kbFiBzfgW3CJDue3em04ZpB9IZc1u12069up6vjArma+7rZuG5JQFhhiLyHJC58WsbEFJTWZwqvdAs85YkZ0Z3o"
    b"9wt4P4qQ6bqZHwbgS9mRYZ6U7kQ94NW7W++L1atCvbbvO+Fb6tt2p40FPNsJ7G7XrMuQJTYcHvMkJwq6FD7S5Oz6"
    b"yBfOUeZJsSZ8UbTbLQfn+B5/Da9BpomgHEZRA9ZJZh6SeW6UfF6rWrcQSqMAAbNutdu2F6YxsoOKn3Wr2Wx2vMS2"
    b"ndy1khB8r97ndlPCg4L0HeHn49cAUdgZccXb7foDhfetfmXCRV+KsV6PXS8Ur4vYKiiZs4vjr/bb9XrVcp3ARzq/"
    b"bNtfke97UE5FF6yLJgGSgDpFIAlS1eLFmSFgYaqul3y7ckCEzfAgNX+2n13pptDkk+7uPN+iL3Sey3gcfHsNOWe/"
    b"4QYmk+BpE0LL9WGdHTuJ0yR6g502m5aVE5KATTtFhNFHmZJwG4/c0CzBcsD41wGJz3W5spot1ZIi7dEALOf3Am/Z"
    b"Z8tEP9RobDNlCr3GVxK/v6NVoOigvK9NSa6NdtAP0NPGgeM53bYsZEIrB2w7hYApyrMNBcpIBCzVXy5luzT5paV8"
    b"EL3igSU8ZCFO/3sG0pyvSO7n+Fg9d79cci9LeZT4kOKQT/3Xjb/dSLcZk3yW5SVRgEWW2XW6dpRSjkQT0aIKTQnY"
    b"8e1ON9bRhcyTqlW3VERTmifjd9MzLljES8WXvxDlK4SKQnbc/JX4GG8/e4IP9jKOKezFHvA+U3+zDRUfwgiO3gt8"
    b"VGm+B4Vs20b6eMMfkukt8NuwU1ISq4sUEdBRptGW+juPymkuzl51h4cnDk0oTgSUA8D/OaCJWtRnpMSPovkz8NDs"
    b"LTQgh5bZ02IxgIi+UeChFnuHdiFqSJf+stTG0fukHawS/ueg031L38Iw9WmBFBkw6jRlddqtDZBin1r9jdRY7IEb"
    b"L2TCV+b7gvW6kVGGKj4GOBdMuZvIq5hEHO+ku80FlMipYkxPh+FQTg+ObrNBeSV8ME/Lbtu273WYLgBe5Ge7XXiJ"
    b"1WPCKLJpkYTtVgepnecP8F85zC8OVnEabHUdin8CnUla4kPdHvg0B4lPAqluB98JkdpfwC3KgfPIPIHX+LHAc8IL"
    b"VeGa+ZGy0g3Kxy2Xm8SHjNdsOq12p9tt229vobdDwuxll7JwQGmKjKEkRCUaE96Gootq+TIY65bqUl8IPbwG2MC0"
    b"QmqWYP8uddBpEgRhQMNJcvmiCs1p5zzTnC9ywywjkmoN7YU9XxJ6ONM6Qr4wojo4VnxVtHgO15k2xEOJQ+q7FVoW"
    b"ABHkNB0B4tjZOje+Kr3iCAFzS16ZJkzIjRIkPPbACExe5gehmLca0Lg5Y643jTZ5crQoPG+xKJ40BG/+g4a4EpWy"
    b"Ru6FPqp/HLKr+bjepDq6gyI62Dcae24Sma9y0Yu/Ar9ZrNZn+lrgKX3c3FiJELGF0eLCPH1q9/nnXguyvKuXdpBn"
    b"hwy5UKPbhRlZVCeP96ijJRnnTxRcABgCrxGpVij2Xx36ut1wI8HZvS6dgh046a6/oylNQ/Aql6BrNU0+Xx3jm1E5"
    b"F3xQzoHrpeJw75wAxJzzJZjUe77DJJNPPXBSpSjWYsG+tzAiZ+57iznk68/xgHVE2qaeEXgFnwjngg+mwfoJXsdu"
    b"X0I7Ck4N4bv0fbtEhyrmlQ/xNS416fDmwhBVE/+m5SmMsdCOzq0epCmuOO+XFnlseTL5fggfWtrFgh5AyIyH8BQv"
    b"gKcisL/lqtrdbGGOSj8htCqXasJ2Sb5ne177iK7ZosIHHbtvOBZpttmWXlAH7FLPVEBpQLN60zGlGFawfVKEYSaG"
    b"k8cLbhsWjUZ/vhDQmuezbTYaYZT/vM/pHk3qFgkOAlZJqWariUBTuZSSvGFdOqiwmyervaEpkV/C45laia9wTE+5"
    b"XV55b/IZuU4OZ/jmwqcDSm6mzPvUaDwQ/Bx8O5/Uq9WWsygyxzg8tfLRztsR+CjAoAhjgyTbRK/dgqTNM3g8BEtQ"
    b"BuWTMsX36h6Xl7oVpuRo4hHdx6eZ/I5HTclc1uIkPbB8tcEDvUR8ByhEevRnUVzmI0DPRaUZOi0AVuCFbJKQjett"
    b"yhqyDLwODwTDlOe626C047A9z/cWEWFhm7QB8amWwRcPhoPBTh+k4lNeuFCgLCiiS4Ntd0F8cL+M8Pq7I/lw/t/e"
    b"4G7g8ykDqmhptaiYFjyWteiOCE8GbknK6pX4kpB9qhh/iuWpxC5jDMILA957O+FLkJ+ptx0u0Z+d8JGW2mYXZJ6c"
    b"/sHn0XYKDdAM96PYgoLkgnm6bbStVqWiAFk1gF1cXFQuNGBVNOyo7R8eUcdICSW+wJVa1DP8T4fXOAglzIQhv2Py"
    b"KUaqr4Twqf+UPWi+RxJPsZX55syXebDOPspR7X5vlPKCiqYBH1qjjsarEBHgJLMLXlXhbVA/+3G+kRu9vp7hSxLa"
    b"uS0XIxRkqIBzSTtW1mQr+KJYEQ6ueHt6/s3q9ws+D+FisHgi/ahw96xKsXDg1brVseqW06kqwAvmKx7nfFRjhEEx"
    b"DfNfi51Cc6Whq7K7Xh71FZ7vh1SEfZxdio/KrD0DPvwiYK7uU42cbwjQhlRpCq9aqerFDgfAyoVaZ/isDY0Wy5u0"
    b"KEn8ODmXEnyXGojUbBuCqBjlnrJx4aJn8yHNdwdz8M0fDZgHIpad6Nw3Hx+pvG70F6Rfj+3SurCsaqWgg6MBsHoB"
    b"GasGnwAyXuXC4i00VWvoY6b6ODzPl9DgaZt9nrxr8pm9Eb68x4mewMyy3WDwqHjw9X7+JHj8iuaT2cxiAetELiQ+"
    b"EjC1EAmtigqOsupWizMB8QGUAOuKj97cOmgJg1h1pSgWaWbCeBv/DAB7JnUHFGk/06/kqDE4NUyY9McBXAO9+n3W"
    b"T637YXu6NPEeVdzhRwsKLrT6/YAc8JIjvVU1F9NysKTHLGCV6SqVDuBobpHklW/s2Gn6td2YG/UnS3X3fElIkn4z"
    b"/izKstlyMThaD8aaXs9yvrkeqanZ2gLmiVzPAcYLoxB8VGY269WjJXx15XD0QqVuOx5189FbcXhfdqcbqu4vjs+J"
    b"p7qhTLUKfMXEt/NBVm85OF339/eK6OFhaRf6zXM2MdOnWn9I9olG12v4UWIzn90WwAstmn6s+eB6Vg8x7822bTUP"
    b"pIIlttvtbuBLO1Ae4H58ponJEeYt0evWzdK8BDs9Janaczjm04Dzh53imz8UaVGHmVr/gfhIwBpdn8QCtgWwQjGz"
    b"CDRFOscbbcfzaHvM2jj5RiRt5rZshbct4aS0S1Hyx8Do+Wi2hgicxfrakPLy9K4K/1lmnpeV+PbLwliL4CnfG9CP"
    b"/Q+NLkXfywuaoLRbLXEyg5CDpyR05AtH9v4ut2qzMols7pQ6jhjntjT9i6n7b7ZtI++lgfe6OWprqRVEue8HR3PD"
    b"yMt4//1qRrNeCvTDMt/9MV6eCFHLQD9qlGrsS45l4UiavMUneAyok58Aos2VqfXlNqMkkCZBR/rAtqN6VfaqovZv"
    b"yz5hOSN6R217vuh6G/P0IPCFB1qemn8mfIWWwjH1O61lBvQiNeQ9yZ9koJZlqRSeZ3WDz+r01Ej+0vVokBJ/qelu"
    b"s9XuyRFmfp7uZMKP1t/G2/7JVUzn1yub65nIy3no46PgezixzyNUhVfzAuFDhq8XNdoxHm39cQtRr1od16NZtdNp"
    b"5717qyvq+ebEHaU2DU5p294pH3PKk3oIltGWBHdHsvhVdJ/fZRjhUzDEd/9wvAoNadrX6AleeFnRpeaJdpzgrUtL"
    b"OgarA+N8/7QLOprPH08XUr4Gz/MCtI1Ou3kkIDoNj/x160Wpl2UZXecmdbAwwlDjb/kECd/2S/3s3qBT+CJewxW8"
    b"hFoh3SwUohV8wJN8YSG0fH363dL8hc1za+7NRl14Uur7NNp3us2m/1lOAmnq87wmeXvjS0U8fX1U8uUxone2TGC+"
    b"e8FbCh89vTcCTQmPLvWk+tMx8Cp5wVmnbo+f1i+ltqnUL+nySbtTmi611RUJZr7vemiHHMfuIq3CQP33xDeiDHeK"
    b"2Xbzyljl5pf8M3NxuvzjqyuJT5Du75ezXTZb3hur5IrqarpQ5PMvK6Wl8KhjuGBGqr6ZD3VnSldGtsqjpVfXyQ89"
    b"oW2WLvSLHNopbLa6Tqvpvad+5h0ZKTlhID+TpObwIv0MXHfjlo2aQijxCeFyfzjszwM+KLyaUg/BBVWXZRkBRvHl"
    b"9nlZl96CYgttVjdbpnoU1/UFZpLjut1ugK8SfDrgo0PNzM3plK7rRT3qBcoh00S17nKBM03xSiYRR+Fux3z8Z4mU"
    b"eDiU+HLABW9PI3SGPOMNUb2oXdnWRUk/+lbVzkj9E6wzQFxpHY2WaLsPh6tNL7VbbSdNnW6XP9gi/RBQs9KoN+Vd"
    b"CdVtyM9rQOrkqfdzt5ExRaMeXswTfHPoN3UQQe/vh0eAnNRr+JKFsryZ5sPiDCgZT9WhFwWgtfWoXDEnZ6RdLBdZ"
    b"53x0DaWP/hXhhU5Gt0N8aRq5JqAIHr5uwxIeAPMBaOxt88t8wsNQ1Z9snbvZYd92DvuygIxI6vUHfZGP8IZ95uvQ"
    b"Fi00rKvIqUpPhcddH+TrtKyLqjG0li0TPjxtnxGqsjZKD5/CJ0y5S7ts0tufhP10SwLip8/x0YBG7a/si/paeR/t"
    b"zR8bKPHxJsvDA+pOhbdYPPQtwFH5gu8OXf5RPUkR1ChZVFsbY8Fmy4t/88GhgRVIVU1NOxYpXZbWdTYUX2jvhY7S"
    b"e311P446psTlDUJjmY0gghL9oBovDa5yvgMAp84ZvvtBrTEYPjzJhN6bhbsh2nmatlQ4/tettt2qV/KyzMiBlZ4r"
    b"l75Yqirr+cHb11ca5x5E+Sv9oqIMPQnxbbd4gk9LYAnggSxQaT4Kicp8pYuZ6MqNaDmUPkLzIbrsdvupfco3HMA4"
    b"EYFqbJ7+Ljs8odvtXxizMxrJ5waaq0dJwnEsHptp2/RRFqIGtfMIGNsdkq/rBEjmxNclU0WIVRu6MND0MxcQEZOT"
    b"XXLK91kMmZIkvzpr793fX10Jn1pHfMOrQW04ZD4X8u2W3myIRrc0HawXM+pqgQe+lidXfdJFS+h6tm6YBvBXW9+o"
    b"gqze6kR+uw281O7ykipOZWoYqGuOCIuUwu6b6sl1wceIYpx8/bW6FvtessMZvkFt8CB8nu/PnmbZAvm+cZLc85av"
    b"mvNVW9uetLmWNHwoY6h/aOupZkqO5wRIDQgsCk+quPzegsBz03IETX/xUjRR2ucrfHGO1lOD73Bo7E7tU8k3pLse"
    b"dk+o4eiWCRrDF9n9Qrd/+hozQaxcdpSyaBeA5wdy8JIdKKkTLO3Hd6nra+d0LYczNqOU+ZL0Fy5hKl+CAE8IppOJ"
    b"vs+D+LIdShhqIcp88wekR3I/Ms3ljKNLhccvTSvnM8a4F0RITy7baqqLj3ZdT/r2JlsnXTXgkSV2aVNXqFqqiGs7"
    b"Mobhc+Af6XfKlhjzz9IlQDbwJvnNApQeGrv9fvn4+FA2UKGs9bzZYjjs88S7f3HBV+RaVW2dRQ2jPbBiXYp6fFGy"
    b"4+kKO5Dsl8putX2yq2s7+qas5ITvVL9vrk2Lk5fp5G5yOy70Q/Zr9KDfYrY7zRE0dfFoetinKe9icaH3v474qgXf"
    b"RetS9X/kULZuj2zhi7sqZZzQxYIn+iWB/x0Ay7me0lqt8P9qakxj1tDuDvLdmvoddvvssHzao8xWXcWwsNLafrZA"
    b"sh/2uWO6UKNrHV3KLZIA6xOA6GJ3cw652D1SapY35duOE6lb/ZR+38Gl6YrJJtfX12tbLX1ThWgnK+fL2D6hH/UR"
    b"u6JtKviWMsog/YYXPHQvomfFCKG6PFPzXfJUo/sLaM/Q12MYzyne6dh6x+9T3eB4djGaOvrrlU2X9MSyqyLoMbS7"
    b"wzriOxR8a3snt86V+FzwqenovEZbftXqRSlD6Lm1yhAVKmXwGObpFJMJm5O6et5y3iPH1nS+dieOLeflI4OcTMZj"
    b"yHY9mUIyNSYrpqWrFZnleT7Of+BzdsMyIKqd2m451POKhwvGK/FVi232on+gXSUKkoUJBhFihsazUZvEgRiXH5fy"
    b"W3qObUVedXd3y3igkzygbghAZfaFT5B0t1gCeFfwHTh+HmbLve0y31WBR/mv0VejNgqfsjMmllnRnldcZC3TerUt"
    b"2DSss5XCPDsqH9jRR7l4lpB5FDDlYqQYAYQC4u0tyXNzM3lRM+B8o9zmT9wJ37F+sx3x9fB1xvpdmXygu7pq1AZD"
    b"7YCW7HmVBmaFfCRg9ULwKpQcDPnoml0dOTvJJ93P81mqTmhOqsubgtJWhy7HfDu+Xb0EdCI0XLBer1Z3+SI+OROK"
    b"bzCj8Hno0Yhif3DcU77hvfDR7KlfUeZ5NPGUDTJVZetNz2Zp9IImPW3pYPkVIBuk+BoUFy9lxdxCWyoLwy7FER8a"
    b"TtdB+pX+5jdp8PK8prUaTyZ3dyYgm+gt8y3oqvOD1C9YnCiO+UDYQJckDWG/UpinVk95oH4531GySnhtP4h1ZrBD"
    b"p9uxoxiVp+aj6UqsOkNNCTqWTUyODnuyoowAwQqDvLkVqDIfPno7gGki4e2keaAEf7DX+92J+10NB40Gz2nu+9YJ"
    b"nhAqj6vm4tWrZfla7SAKdJ736c5HO6VbIVS/S3hKvpT/S5IXINxOtGFS5ByNVy/ENhnTU4k3t+DTSCW+29vBbH8o"
    b"Vq+HLsK2S3xSXl8xIN1RPuxXKkWjkKf1qoKScKr2pNUmaM7X8dNcPk4SNg0GuwFdxUp4fKFPkRoQDm9vx+OxZrsG"
    b"3mT1giB5q9yLACcFDUDF9einGPbKxNOr4BsOS3cjEx/Jd4SnTTOf+FZ5eCgls0HYQjbWeBxlWiH1RY6Yo1ca3qbp"
    b"i9BNcu2QFEaT9cuKgcb6PfVE1nicPxC+YYlvr57l/jc8/Y0Afe5oq5VybLmoXshOe4XAYIn6tg6Fx39abXUNaKvb"
    b"5RzYTr9YPm2dRg8LugkdpfAhm0vSI7w7jTQWPPrUaGxgGcSDfY+ueWTHI/tEeLFd8OU3Wi+XZT6KntrN8uI6r13k"
    b"Hj9Z0q8aq9VsBZLaOypH2CHkI9HABPmKJBivCWPMfGPCu+aaZfX8shLFSKmxXiNeN1jyvFBzPDyAr9dr9PY6vuzb"
    b"9mFX/MqK2WzwLZ8irIs5kmadfHWPFzleSwrPfBfQo9sB/ciInbrKmhRHz8Jd5+oVxy5vgW7CPQRiDmGafNfXT4eS"
    b"fhRLN6Z+y905Pm4dqlxOW6doZ/EESXZv803OyIP3yWUV3iYfzSYkUgGnCUer9ct6Ms7ZRLfrCcDWz88/sYhxOoaM"
    b"nDNG9HMP+56s3P+y3lb539XVHMljN1sOjN9XcdXnKEKStdRUQQv0S3Rq8tA0d1panYDuxOXCP/by3bKA4mMOmIt3"
    b"AzwcvajD74yoyF6tiOxZFh5IXqQFgx2Nlnu1dH44ZJebnO+JXt7PjF+wgvhyycMX8TOiOgN4bJpFm9cphdMvu2uz"
    b"eSap58q1ZQibOoVNyPk0HtRbi9Uqy4N2JJ0ol/P9/Pki66eALnO2PL/3XJMP5ip8OSQSRL19jsPAK73bLtojglN3"
    b"GmPZgWM79HsOUtq5pQvT4pf11Kw/JrmAUxzv7S1s7kbwcul+FnzymODyl5eCpxB7OzM/EN9+39ke8QGw3jKCZEex"
    b"mfrlX0viSY7AknAAv+H1Ql2A76dUJk9V/LgZCSBZ4WgqjjXm6HHLjkd0WrkcUGO96NeJ72C7+73jFHzdzX43LPj2"
    b"e81XAF5aeRrQWpl4uXgdPa/V9Rme0KFSD0fJS9Vda7VWUmNK6FBuRka4fkFgOYqo0O75mMtcgkd8U7eLlr2wz657"
    b"2C+Xcqvnfo+macZwBR8eNS4vT1U7Fz9z8VrtFqlGeQvxTVVdxCMuRQc9vlM19M2YhYKI7GF0uFySKTgtHhCen78F"
    b"lFCzJPN0tRM2etlhj/h54E4CoRPhpgHOQYlPaJe7Xa9n2+XAecynWlnINqVqSx+iwuMaknMYR/l80eAIAt5Mpitl"
    b"bKsi5yFqTldaou/5CA6nCwS2a+9tsc8d7JP5wLbbsWPue3g8GBwLONCMuz1NF7rf47WaPOcai0sR11jVJXSwNyOF"
    b"tl4/G+snj8dYOgqGa11nkuFOdbrLP3zCt1rpdhcMa+Kz8xiaoZSBz/FveSFZe4eCb3DEpxmzI8QcD3zTKfkSV1ha"
    b"t2tRb6xkey6EeC4LomL9mlrAW/Uj07X+xPfKFc0uWA77LFPxRfh2HFLo0GfwPwi0O7LPI8LBYOYlkXNKOG3ygPKa"
    b"M/G1qkTU8Avy3U4pwj+fWT9LfD8h353qh66v10VMeS5FE03H40FNCJaps1bxZUdeuKf8p44b+S/ruWv9dEmVzBkz"
    b"pftF6P64UoZHEshrjxFsbXJdXhQXTSv7Tr+fsM67iQq448mq+EQBlf+EGqDdyTgDqkMh9AsqxVMrf9h33Nwgl2Sq"
    b"mg8xdaevbj4CbPR4wOoUfAYdF4gIGmW86aqUmn8BkHODan2Adyam6Ke5ZbLWUwoMPFHaHze5Jh86+p34GYfU5Vm+"
    b"hvx6BpUyoB3iX073jEg9uRmV6dbPfx8+IoR8d7fU+lBBZnjqkdvR1GJMzfwd/skXuh03ioLgqHHXfIqC+Bxb+GZ8"
    b"HpS0J3yRCMhpnqQbCd90uuYjVCWVVpRjhOFA5wGfyTh/cta/o1p5NF2VA5Fpolw18ClYrW26PDLmO/2N1t3QUeLL"
    b"FfPZK7qPYDCf7an9FT6hy/katQZfPv7mUb3SFpcbMQfn2Qln8JLrFWtdzgzmsUtwueaRCnV566NT8VN/kEvv0eju"
    b"DhErLm5OxXdBQn+0oya31+OkxwMYmrbwVRVinzPox3xPy3wZfL5c9Gq3pzpCEgb++Zf1Gq/c3OR8/K6MExDzxxR6"
    b"vmOUNmAk3dBE0t7zMaAu7O4oYb6UL05PEunb0ePuGtLnMnC2BxstehPhBrA7Nk6qaWZS22Dxb4wb0C9NuXzhu1rs"
    b"takSR/L1SoY+Gno8uZWetejt0KjdHSd4hQenopPBvZAWy7BRZrshNBiCnZxeIJk2lGD73d7sBPeS3OmxPWX7nFGq"
    b"aORo/PnZQ7/f68LJYPLw5Zf1iY8RHg6/wEPiux0d841vKfyfINJwejViW59O1+fUfVY2bn+3U5jSltiB7lLv1fhe"
    b"554UZTvikwrNsV3iW4qPQkP2QGLczdBITOmfXtNEGUZizkp+8gGuqAaDcY453qB0QaihR1zKKHvlRg81KN4mjLUo"
    b"9yx2d0vaTbVh/jTg+JLmNDHuiTnDtzP8j9ZOqblc7g6zJW1LuA7awSXxZT2jFr16WvYbFjU3qoQaq3mX4K0obj6L"
    b"249ueL7FfBP1ibGWdCTWy2+KH+Jvs21JC4Q3Ee1+Gnj4RBxFcfLrK2308uhZGoCSfvhzQGU53e/6u/6M3dSoRfuN"
    b"hoU8Jmd6ykdYdGcTZZwc+EYj6UylAjH4ZMqgx19rAYMlwNDv7kaUyfDWCjmiCKlMF7wlf88l9nk4yfCFK3LJBi1n"
    b"FEfhhDtODxQ0LWvMnelqcq1HdVxBKzwui29NPtZPTxwgKo9uuU3gMLtWW+pcmt7yW6vn9fNxfnwJzF+M8mt82j73"
    b"J3glaKaU+PkkN8DANu9u71TPk4d+Bh2LzT6z98jwlRrWa22gKs4Q2praO3a1iUQhPkWoHmmctM7Td14NEF4Qnfyy"
    b"m2/xVPxU40EDZ7crJfwD8yJ+wnQf2Dwt3rm54XGqUgSPCOV6POUAoYyTZuf0hsISGaeqFKHmFSAysFATzRvZ6ru7"
    b"4/GMySebffirA9nTjdXtmt8Cpp9in3TgzjpDp6v6JKQ0lQhoUT9YgHJt07ekKhyN8tKEBwqS+FRooRdGpluKbrBe"
    b"kpcPGna5uh6p1tDA4xnTnTAK2koGN7xUWgikyvyFWJPmAmXOar9y1Bxmj2y/58m9zvkbPR5FaqStstrlhDfecDiT"
    b"cW6cgrDmeEp7HDcMLM26JMXpyqyOyS5HI5UkFJ/s4eGvljH0iKMqNwY3lGjUWI2+3+BUjdb8W5745pdzfEfVdaZK"
    b"7F2Pu3htpTSEwnuInxRal0sUZKiZ6SDyOE+HOLnO5VupSctIapbx9YiEe2HDfdHtzHrNdTNHG/Zj2T+AcJNiqR1Z"
    b"opP9E3FTNZAZ4SSsbDsIvuXLfczJ8iZ+z/ZJv3a21shzvpwBSv3A6yE9UUCY6ISAtVrRpOgaDM9Tc7wuiYGFe8nz"
    b"NJXdLImcgRsOL4ynPysFGPLqHb3HeMWESu2h0K6R7O6ug+C8ffb7wmRPD1Nnahv5QXiMQEpGS6rSryry1/mknNkQ"
    b"CFd0pLdknatrllXzIZ7k9fCLPvDJjYgiIUnpgmQ4Wb2oCTTXL/nWs+bTIzj2UbFhue7g5oUuZjoCRNM+O97dVAW3"
    b"GTz3bZdNk1F3hOfDc3j8SmUHHdDzinWcKjy1N8lfpselIyImMvvNneKT5M8nS+ikaFgh/Yxu1G4EV7Hmzrq53y6s"
    b"hLlKNaPY65nmXZAahm74LqMLFnPG8vn+ajy6VbEQfejz6oYHLYRXbD7SFmsx7MrxJjdki7e8i6U2JwVQVXsvZLy3"
    b"Iwq/yv8mE803ZilZO+OKCQ7m+ulL8cu0zsKRflSq0FU/qojpyzRUrNPlX9iGumWi2xhK5iQD4U210bHlrtcnfNNr"
    b"3rq6kfxhrMlEJkrPa9TgEl0kB9AvP1JX1F0bu7UF0Z16WtBOgpSEPHzH15NrYfJLR4rQw1dik4GO7ybPustmW7om"
    b"41rdKKMjNdd5KijwJqNrdXi3N2W+1QtPlNZ3Iwq3OZqxaPiX8xEVsxWAmk7ZdRD8f1TAzrk="
)
W, H = 224, 112
raw = zlib.decompress(base64.b64decode(DATA))
colors = [tuple(raw[i:i+3]) for i in range(0, 192, 3)]
art = raw[192:]
sin = math.sin


def ink(rgb):
    colors.append(rgb)
    return len(colors) - 1


dark = ink((5, 5, 28))
skin = ink((179, 73, 123))
red = ink((252, 29, 37))
wine = ink((97, 3, 32))
white = ink((226, 255, 255))
aqua = ink((37, 238, 255))
blue = ink((75, 135, 255))
rain = [ink((22, 46, 126)), ink((51, 101, 185)), ink((118, 198, 250))]
rng = random.Random(68)
drops = [(rng.randrange(W), rng.randrange(H+12), rng.randrange(3), rng.random())
         for _ in range(145)]
windows = [i for i, c in enumerate(art) if i % W < 49 and i // W > 52
           and colors[c][1] > 145]
bolt = []
x = 25
for y in range(77):
    x = max(3, min(29, x + rng.choice([-2, -1, 0, 1, 2])))
    bolt.append((x, y))


def frame(t, lightning=True):
    p = bytearray(art)
    phase = t % 8
    flash = 0
    if lightning and 4.2 <= phase < 4.72:
        age = phase - 4.2
        flash = max(0, 1 - age * 8, 0.65 - abs(age - .23) * 2.5)
        for x, y in bolt:
            i = y * W + x
            if colors[art[i]][2] > 120:
                p[i-1:i+2] = bytes([blue, white if flash > .38 else aqua, blue])

    for i in windows:
        if sin(t*math.pi/2 + i//(W*3) + i%W//4) > .71:
            p[i] = blue
    if phase % 2 < .42:
        p[40*W+13] = white
        for d in (1, 2, 3, W, 2*W):
            p[40*W+13+d] = p[40*W+13-d] = red

    # Hand-drawn eyelid follows the diagonal of the lower lashes.
    closed = max(0, 1 - min(abs(phase-s) for s in (1.7, 4.48, 6.95)) / .16)
    if closed:
        for x in range(89, 113):
            u = (x-89)/24
            low = round(32 - 5*u - 2*u*u)
            top = round(22 - 3*sin(math.pi*u))
            lid = round(top + closed*(low-top))
            for y in range(top, lid):
                p[y*W+x] = skin
            for y in range(lid-2, lid+1):
                p[y*W+x] = dark
    else:
        p[25*W+int(97+sin(t*math.pi/2))] = white

    # Two independent folds stream from the knot.
    for x in range(130, W):
        u = (x-130)/94
        a = 2*math.pi*(u*1.14 - t*.75)
        y = int(86 - 24*u + u*(5*sin(a)+2*sin(2*a)))
        width = int(3 + 5*sin(math.pi*u))
        for j in range(width):
            p[(y+j)*W+x] = red if j < width*.66 else wine
        y = int(94 - 12*u + u*6*sin(a+1.5))
        for j in range(5):
            p[(y+j)*W+x] = wine if j < 3 else red

    for x0, y0, layer, seed in drops:
        y = int(y0 + phase*(124/8)*(6+4*layer)) % 124 - 10
        x = int(x0 + y*.38 + 2*sin(t*math.pi/2+seed)) % W
        if layer == 0 and 38 < x < 198:
            continue
        for j in range(3+layer*2):
            if 0 <= y+j < H and x+j//3 < W:
                i = (y+j)*W + x+j//3
                if colors[p[i]][0] < 130 or seed > .91:
                    p[i] = rain[max(0, layer-(j < 2))]
    return p, [tuple(min(255, int(v+flash*k)) for v,k in zip(c,(66,91,112)))
               for c in colors]


def render(t, columns, rows, lightning):
    w = min(columns, rows*4, W)
    h = max(1, round(w/4))
    pixels, palette = frame(t, lightning)
    codes = ['2;%d;%d;%d' % c for c in palette]
    xs = [int((i+.5)*W/w) for i in range(w)]
    out = []
    left = (columns-w)//2 + 1
    for row in range(h):
        out.append(f'\033[{(rows-h)//2+row+1};{left}H')
        a = int((row+.25)*H/h)*W
        b = int((row+.75)*H/h)*W
        prev = None
        for x in xs:
            pair = pixels[a+x], pixels[b+x]
            if pair != prev:
                out.append(f'\033[38;{codes[pair[0]]};48;{codes[pair[1]]}m')
                prev = pair
            out.append('▀')
    return ''.join(out)+'\033[0m'


def stop(*_):
    raise KeyboardInterrupt


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--seconds', type=float, default=0, help='0 loops forever')
    parser.add_argument('--no-flash', action='store_true', help='disable lightning')
    args = parser.parse_args()
    if not sys.stdout.isatty():
        parser.error('Run in an interactive UTF-8 truecolor terminal.')
    signal.signal(signal.SIGTERM, stop)
    start = time.monotonic()
    size = None
    try:
        print('\033[?1049h\033[?25l', end='', flush=True)
        while True:
            now = time.monotonic()
            t = now-start
            if args.seconds and t >= args.seconds:
                break
            new = os.get_terminal_size()
            clear = '\033[2J' if size != new else ''
            size = new
            if min(size) > 0:
                print(clear+render(t, *size, not args.no_flash), end='', flush=True)
            time.sleep(max(0, now+1/24-time.monotonic()))
    except KeyboardInterrupt:
        pass
    finally:
        print('\033[0m\033[?25h\033[?1049l', end='', flush=True)


if __name__ == '__main__':
    main()
