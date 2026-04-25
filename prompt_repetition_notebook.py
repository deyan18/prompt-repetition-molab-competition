# /// script
# dependencies = [
#   "marimo",
#   "plotly",
# ]
# ///
# pyright: reportRedeclaration=false

import marimo

__generated_with = "0.14.10"
app = marimo.App(width="medium")


@app.cell
def __():
    import base64
    import gzip
    import json
    from collections import defaultdict

    import marimo as mo
    import plotly.graph_objects as go

    def tiny_hint(text: str):
        return mo.md(text).style(
            font_size="0.8rem",
            color="#64748b",
            padding="0",
            margin="0.05rem 0 0.15rem 0",
        )

    return base64, defaultdict, go, gzip, json, mo, tiny_hint


@app.cell
def __():
    embedded_batch_data_gz_b64 = (
        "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"
        "AAA="
    )

    embedded_results_data_gz_b64 = (
        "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"
    )

    embedded_run_config_gz_b64 = (
        "H4sIADLA7GkC/22QwU7EMAxE7/sVVa/QTRpVK+iZT4ATQpFJvN2sUickaekK8e+4XeCAOHre2DPyx66q6pjC7Cymuq/qEJHA1ber"
        "PgaLfhWHWJouNKOjb/IKxZxWIp4ypiwsXoDEQzDTiFSySBhDFpFRIPACfITFzY0JY8TiigskcGHsrvY8gvd6O7o/84q/psyQHDDn"
        "oGeet9yM3hFunGfOQSj6OPG6Wv5Tu181grWOhj+mtwnz2kdz6uWHmcQdDXh9dOht1uWEpIHyO/+IHS9buwEJExS0ms9MxazvUFId"
        "Gtk1Sj0q2bd3vTrsVdu1992NlL2U9e7zC8xiuk5yAQAA"
    )

    return embedded_batch_data_gz_b64, embedded_results_data_gz_b64, embedded_run_config_gz_b64


@app.cell
def __(
    base64,
    embedded_batch_data_gz_b64,
    embedded_results_data_gz_b64,
    embedded_run_config_gz_b64,
    gzip,
    json,
):
    run_name = "competition-v2"

    BATCH_DATA_GZ_B64 = """\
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
AAA="""

    RESULTS_DATA_GZ_B64 = """\
H4sIAJCn7GkC/91d74+jOJr+fn8F6i+zK6UtDMbGI51G3dMz0u717a129m6luzq1qMRVxXYCWSBVU7O6//1sCOkETHgTcDD1qTtA
SPE8xu/j95f/+S6PNtu1+BKv3n3vvMtEkcXiOVq/d138buG8K6L865fidSvUWfFrtCy+FOLX4nDqIdrE69eTr6pzK1FE8fpLvrvf
fzfZrdfy+HOUxVFSqOvvo1ys40Soy7eZWMXLIk6T8mc29yIrD0dZLlZfOs4+puvVyYFlmmViqW5eZDshD8TJdif/3vSrSHJ5lPjy
WLorTg5ieWwdFSJZvn7ZqAOhS1HIy+d7VJ//5/TJ0mwl5N/zfh3nxbv//b9/+edkAGZiK6Liy4M88cX79XYwMg6CEVNE6MxgJDeE
EQcYhCObyXDcRqtVnDze8HVmEPxwEGJEw/kMxH/sRK7A+ZIm8j4tNP/2FBVOnDvFk3BI8eTEhdg4cVJ+Vs/wg+PcJaYgp9oh67fG
bEgQC2YA+TKLi3gZrb88xGK9yr9IEJMvUZK/7NE7ge3H/cVOdeP8+wr7bZrH6pJFCb9TPpzi4Oc4kddWN/veMTYZMxAjNCAIszEY
8aZSBfJMvO5E8HC2RvBwoHca0ZkzrwUgJijwZwBgnyowBSPHEBg55silM4OR3BBGXM6bvTgGvjfSDOtNpApMARj4EPwY4cjH8xmH
F4gCL1npRYEpxKnWBJEW5HJdRfgMIB8oCmo9cIz/omIkiTYib2sDU8SE2vVu0H4XfERGmUv8qbTBU5Tdp93y6tvpGsPHLH0Wpxg+
ROtcJw9CyHyCfeoi158BiH364ICMFsnD2TNAdgxGkMzC2GMjzRL+tALBFI6YgYQWwyFy5/BSdwoEg+904EEgVB4sPKOheIFGYF2O
A4OgUwqTCXICYOEMUB9LJqQPJRX5qV5YprukkO9Flz/B2DStezVKz8HpPO15LhplHUem0gybdPkUdSJ4OFsjeDjQuwBxYfMzQ8EM
8OuTC6ZQ5KBlHHalmWMzg5HcEEbMQLIrwD5ifAY4dqoFY28zgeEXIO7PZxxeIBWCLqlgCnEagnQCJlIozGHI3i7GYIqRkIBiDEzq
5WAURoKpNMFfn+SfqEZ+kjpcM/BRJ7p93zwGPk5W8WMKW6novMG4FeQMGEdkBsj3qYlvyGhB/nb6HJQdltAFKYqABcifG5TkxlBy
kKjgnCCfzQDKTlFh33QQgqYDjFW00pvPKL5Aj/AuPWJwwDMf6LoIkTcH1G8nSQySonUoa3SiO5pDiU4lSx7k4aITxMPZGsPDgd7U
BwpKfQh85HszALBPXZiCMYSF7Jk/UgoOnVZZmIIRU5hCwxyFdAY4dsqKx2h9xnW7P3kGvi5xAHM8cjZSOiS1TRrQLmlgCHBKYLKA
MUTwDBC/nSwwREjoghwVmGIXhaMs8thUkuCrWG87EaxP1gj+XRTF64iRUU7dkYL0bFpFcABGC+Ph7BkcO6IXDGTJghAxNjMYyQ1h
xCEMRzdAcxiNnYLA1MsM0qXU58id0ct8gSAIuwSBIcCZC1uSYu6iIJwB5OZSITuEgamZJNQmn9C2VKMjSbVwKmGw3EkkzqzPjs7X
KB4d6g2HgmrWAuqNkxwSTisPzGLJAwiWqvCEhzMDk9wcTByCinsDlYQ+AzA7pYLh1xs0JIkq7/PnMyQvUAx+1lE8YRZ3ymFVfJSO
VD0VvrESCrP0aB287UKK0KfIG2Wq5vNwK+ySeNssU+3ylYGck0HoI0ZngGCvY+EbNHol++38WTQ7jB0GZkd6/kjzBZ/YwWAUTg9z
YLKpO1IrBj4LR8MlrzfI1YCJTxBl8xmQFygH7I7jbLgAdAbLlAx9HxEyA9AHqoYq4LCvplhoCixaqsEYM5zA3A1uiNyrBcO9KF6E
SC7vkrH/4hjZktWIL9R7EG3lK5PlzipW2Kxfnf3POEm8lFhK0FfOVt7n+P1QL0+6jdbdiVTq7DEL9efrej1pHD5ewwV/BE4u5Puf
LMV02PfJjHEYuCtRRXfv5Atyl6h7Vt45+eIU+x/I5XXfy9MYOZtIwnCXeGh/27vERyWJdwlB5f3vkgA5/9hFWfHbXUKRk+3uX9Wd
f0kX5YX1lPntL4/7/+jxh4i2NIIG7QZCAUE+n8UYIdePkbt3ezrflZDfvSuZfDflWKl+S/0NkPGifQD5h44+bvSNu1hr4HheGDYy
VawaOOfSXu2d10PQvE4Zm8E7C5GXUPh/OLyQ11Bnii5twrLXLrX2cSMgZhVd5oRpRcTpMcXI3tvVxVdLydZ8jGsgtdF3qi3CDL0h
7HlWC9ilWEVZCX7Zlq0yg6ssfijOmZfygmPYDwd65zhgXplKewithX0k7Xpr8EMMAz9wEfVnAT6ZD/hYH4DSJPW7pJHUbxX8Q6XV
zWccWC1FSLyBqsqzXVU1kL9IVWlYqzgzwFigdVm3uwd7PsLEWsbMCasWF61IYos+eX7TVlYHRkYmUOu89doxRY8hPGii863WVnfv
5PWHJbvyuVbr/bva33puwhsW9iFaW8PbzYw5CrC1DIwks/Q8NH0/xjnRZvF4mlAcIcinsyCFzJ4UrDc2moZpPiLWcjJUk50j4zF+
llfoKOlxk5Ze0qqrWukmVT+hfKT7G5Ru0vKnlJt0LZ9EZEnpJ93I3/rmJ60v17hKL3geg1OtbgCVFvD0tQ4D0ihOs/G1HiQwlT5R
kCvAL1KXx19UNNdjzBBl2lb/XntJwAjyAmsZMycw++bmy1Sm2QQXbaTLx+2yLoz4oAmcWK41l3GyKqfJirVyaVDrzZVYF9HZ5bW6
4ETr1weuc+iFba2PketZi/9oSrOLhaawMciI1sunXz4HfBaMkJkzonf9aSjxaaN21ypKhqvMqeYoDpujKEMktP2NGOYCLAm41gfY
+HLpBCxZM8CZPqlasx0TbfQlsoozg07AkozTYyUrXeKsxV7bHVhzMzKVendg6/XjoZTbgwxSYLtESzeiAFii3fnkHnX+hIj956uc
gm1XBwukVGbW8jCeVJuWDaA7MFRp5WQWbJAbsPEgsuQcGyZ+7zy7HWnSGBjFYgw3+o1Yxe8Imm/a10zfOao96YVDY1GB9dpPEXGt
9Dv9bqn8ducSl6+lSy/72isl6jX6r1pFl0HZp4joVn1dfLW13p6PUcnTN+RvxX15IN+1QVFHarXQu4+z5VMJvgKuPdUt1+nz+ZhW
dcVJRe/hyHVZxO3FbuCj0LeWhNFUXknGwfwoQnTWxywl+v3B2r3bWOiigMyCEzJ3Tjr2GmuT4rnBwGUptVug2cCGfmfTtrdHLk3t
n7QGqbRT43GRSGvandzZk2aEMm2H0HYQlat+YNYyZk6olWScHlKsNHRag7KhW6vr2OvqJ6rthtneDI2yYGChF7PcK7ePb1fTX5l7
so9I7HNSzs15+0uOOTg61CvVGChLD/sBH6gL2Cy0mpaJpiH6xkpfmWaVeyTfuOc0e13UeQiLMstkUWccLcp0o4WTpPfrM+vZYURr
e30SqinH5QPLXtgsBOCFRBtiBWt399ZkZAYkHCg7mN0ScLopUNuUWTMFul6IMLX9zRik/MrkN0XBpuyucoHwO/mmIq6mzRBpFKjW
uY+YZy1n42q/gw3SaMFTfloi7wh5E7YHgx3gg3R6aLnMqyMP1ST3uI5W2nVu2ZH/3Hx3/SYg+gb0moifizi1lorR1N70hHCY/eeU
DWykE85ClU1PSEdT/DYjLhuok0O7BdmFVEAqMSIJflIWYtxnQvwmylqMfUKeKsUoq/vKWozqx1UlRnn/u4Qhp/oTklBVdPymmt3U
5RnVJYfijMqmIROzp25osLbDgpEAUc/2t3WQUqxiempslLRcpBUb31W8VaPIAGXa7Y7bLkLsU46IveLDnJNwH7o9PlSyclmBhbG9
3yiwRwrHyB3knuKWa8d7IWfPpBUjKeMi6X20PmsOqytO3LSHI9ftYui2mxfggXW8fB7BXD0PrVhVzQnILq63T1FlF6u7l3axvENl
F3f7Tm5HZjFL871ZjNa1VazqHGuzuL8B2C4OGSTaFt6sHckMMUNuMItRQm45SoyQgoFOEu7yxrYsVpEyQnh5qrlT28pQM3f6ZGBl
ILc+plxScGVQ+fS7ZVS5os0IaRRWvIY917WZNYNx5ZKP/sByg7b2rhIHSsa3Ry4oDRD7QXBVZ8R8Gasz2s6Im+U/NOTtvzGKYKwA
VO/Bx+5X4OMxch+vTnxtYcZw2IDs6NHUs98eLYi4M4QZxgQCWsCac4VVoJHbguZ5HgQ0GlDkW4XZWSli6q2ksLdSYmXlAOuVDfHy
ydlm6VLkubNJn0XuvMgny9QSZ+NsVZjJWYtIHY+TIq2WMsUmzbdPIhPlFhAG0dfmk2OmCQ67iNg1WIfuErWnRBr3ig/FzUYkKvX/
iJTFERltE/9xRCr0G/q1qOC4uU3UBUx4k1rzD90j98MxXB9A8waDzBuhtOauVWBdZsxHhQx7IWiu9WijT6dVoJHbguYFINlIcYBc
bBVoQGs+KlrMh4DFPY5oYOMIgzgBpDkovq3il9Eul7Z7Fb2WS8EkfnySC8vE+SnKiieN+R4Vbv3WgrRtMzzkMqvwHmi9S3S/y50s
LSJ11aJBwPJ1uZZ4Rb/Gmo2bPow5p7oeTEF5tNme6QIO/Ent9o/dQ/bHY8B+BPkMQXo/UJufYKvQusxwj4oZdmGgMYYwtxY0clvQ
PBhoqu0otWukAQ33qGhRDzbCCOKejSMMtAx/jKShTqv1nVyMR7G81imir2UF8WqXSdCd7VNapPlrIg1SHucaAz4q7Ay26Aupj5hd
b/ZAA66oUMiXuzTfv+45WTTgP6zSWzb8xxFJ4BjoBCG0UaRwAQvk7TjSA5hPmPLGbsyTozWlI90FTbDYdYPrZSJ5a550zEOYWuQo
sGuoTeJKhwW4Atbo52fLCIO50uXKTzlto72bdm/Fl1GWxXIdLh+/34R/BK7BP8I2UvZh5oPIUeqGVgE/1Id+AnTtOFcMyQ9rET04
D7uk/L5Z17m2+wfWbTVHG+VSFzAQTGrAP3UP2U/HeH26ukymPauqlEdqFVqXGfBRMYNZImm/3UaDYatAI7cFDXMXtqwMGuU/k4MG
tN/jvpYwscP9xn6ZtowwiPP8Ic2WwtnKW0hbff93CYdcB6YvUbbq9JiPirE2bIhbOaOMhogFVoE80FaXwC9qzBcV2m2z/GlErEMY
1tTnjf6rF2BN35BnHLZCJIEcmr5VcE3oGocuEF3k2YvZjT3jQKtMg+D6qCF9M55xoFUOg0aTYVtGGGxVLVduoqza+JqkL4kTVTU1
fxEr58/lKdOOcKpdwrWjNT5DdqE8dAldoivtsdqkPYk2KuPs31WZgFGPt94yE13egHct3Ozt5JppG423LbM0zSjwrYJrymwzDNIz
jBPE7QXt1tlmGGRtuGotbBVmUySb0QBkmQMPMRvHF2S5vK9tVU5uJ093au2sitoTkT2+qiXdIRFquY438qmd/DUvxMZ03hmDbfeE
XamKPKuwHynv7BTuRc1IRZE04Xm6jrL6qNEENE5gGQQuuz6uGL6h2DWsNIfjxgbRk6M1YewatsamPESuby1mN49cA6sN/esjUuGb
iVzD1tgh5o0uKLaMsB5T/ofEeSmX2XmhjIa04NJ4FBWOVfHRc7RNM9PFXtA1NqaN1l+TwzzQajdgXxyDbjgyDVtoq6Jjfm24gb+d
wDQsC5WFPvKIVWhNGJjGGBiZDtxGbxqrULtxZNrzYT5wz0XYLtCmiEzTEFoDd3VpKp/cB36frl73CzonTpbr3UpUq+/7TC2/VXFR
vi0thYRrZTpQrW3x0c5pYhLzkFuF+UBjXaK9OIZ6cUKN0ZC1tl9tWyIxtWXoZbK9er73iXgsC9a0ZfFn2+PUsL6v7qQl4119+3dQ
Y151selE8NvpGsZvR64S9Z6upORkztA85+GpLIO1z+obBBe7HIIuxR7CbwBdclt0PYwh6JKANLaznxG8nTrCIK76jn3tDDf31GM/
v0ELEhz5U7xVHUfkf9LdeuXcC0dO0xI/IdWFQRa0+/Kxtj+vGfydEQ1DHQY1M/uI/Eqso1exKh0JO01s3iBZ3IMlLPoM0THJgpb9
m5ElJr1gDFpS5EHxvED03QLWKcvcPBC6lNDGsnqm8N66sxyBwYslvGSm8E4RfwC2rVHpUDMftTBPSLR6FEeq5KvYFqaDE3p/R3vr
njBsbEs/Iw6GekYqWkoNsnDEr9s4O6NJPo5avYzBKsQIO74NvpIPnz//x9+6Uzfqs4f0jfpAH7q+tglEa/bx8WWzz0OabaLifS7v
J697FrYB3SdTTMGtXYS24A6wi4K3Cje5IdwYcwje1KONnnAzx7tTxxibRmA446DRJOptjOseYfNLJWaqvZmkpInW6/RF+VlMsaFV
6kyn1F32htgYKHEyUfLorKN7sV4oaPPijMYxZiI4KG0D+67byHkbjb6V/CFDPjN1a7Do+XjetfWx5dr6CA8QMZAhZi4K+wxD+UiW
YNmnawwiil0YpIQ1SshnBCm5LaQeDFIeBI2MYcsh7ZQnBrHUbj2DNc3mvUYv5XkMT+hWAKoCX/lPVjshDV1euVYMws50rpVQF4j3
+YxQH74BQElEHeKRZKgf0XlSzFHDYX4Vquq9yBjcjOrmukhImPQdwgrBfN7Ia+4Csc8xdSMsp4zjUFiPx1AKiblCeuPYjQ/bFYhh
OUr5jCCdIl6jnTY1Kc9e2O/Ds3B4goTERohCNSx+UhsLJrlzL+TiUki96tH3rv8eB6YjNtgNQFWgKtjr0hmxMFBY1MSUamLhLNON
BDzO08Qp0iN6DEdsPBe0NyeXM7g/5gzuT+2w+Pzhrz91AlmfrLGsP/d684CJa7jRIPoMmBe7gnw73BdG8GWgbFbu4cY2gzPHl9wK
XxyAElqp78OnalsB7hQkZmYGBpoZKEYkeBsjt6/YtSqakbfaxHle7p8rLV+8qfYyNMKBdk8ZrktodfnMORioTVYiWimzWYqTxTFJ
6kBbkpiZ7IHdp0Lc6Ao7Cl/JTsUATaUjlzcHa5VPWfzQvUP04eyhhKk+0PtCgOSK57kE0d7oY/VIFuHZp1BMoco5rKBJLjrnDSq5
IaiYg5RJQJob0M4C1U4tYuzNB8kRzv3G3ixzGqMg90iarURW5hPEmcjlf55j8VJKEFPQa9uRtXtieQFr1OHPAvuBwmMdb+Jy3w7s
ObskVh0vy3/KJmYiOhDWru41xJa+M0fYzmilKCBjsTVukvFlWsNk81ZQL4WQ+Y2NZ7qh7E0Nvh2iU+77iAmsmoY1NsucHbC33hsS
FovBWNpJ6NtvEbKTbCAJ26LUhVQm2TpUYZtMZulu6+Txb8LZ7PJCJZtm4u/7qt4pdpNsV2m4XmPDhVmQMDQsE/0ab3YbJ0vTjbOM
ttEyLl4XR3SZ3mUyAHk9qFw+emNP5v70ro6fP/zhcyea9cka0PrzOJUzgdrxjoEhvcKV5Nvi+jCCMqxghoQYYfzmUCa3QhlYJyMv
cxs7TcwW506dYmayCEHD2PP7vc6zGsY9quVTum9zli9V/sg2yvMfHCMEaENltL3XNW50NJstAUO7kChCFiUjKp+k4qelUcxM+RxU
ja36lvomuFK+IUPeLXVrK6pfQNNR4Dd7KmoesnwkS7CctPoFZEFDQhDjM4X01tUvGMMKimhvxy6bEJ2k+AVWds5xv4PEwsEJ3Lt7
+TV6FE4ixCqXC/JkJ+3YUWTGZA0MhgRnKCaIeDNCf2gNzJ6QFxE/PqmYTPUfKQczkT9JkMvwzAlRty2P8UBNcEPKEKFj0DaqF+si
pWFydwVYx7Mg7F9X1o901u10Iyx7AzPpPvdalMubVZwXUVLuzvMinGWUyLPJs8jUaBcb1RBA5WeXC6FoI8roJJJj/S7ByHO+bpx/
VTnVrrNRh/6UvqibPEXP4vu75ANyeHXmIzpc9KM8GJT/+4TKbcGrbyqaH9QmQqrKvf6TFOPV95zfVb/2e1RfDBoTH86MiYdonWvF
kk5/sta75fkeQ74/03Fx6/5sGBYJVU275wTpFDU+sL0guAdo02Ph6ATppeP5oZ40TFf1aIVSe+WPMfH6C95tAn5o5mxtPpw4cTai
EFlebgnwNV6n1cfF3qBUOc8PR2eUYdn/z2jRj14utRKhuUv6PWyXUOdP7ab5zz/98uHn7kTlb6drOL8ducprrHGEMYQ9IKQXu8F8
O1w3BlGmsNRazOFzzhxQJrdFGfugXFupVgNE+cxx7tQsBgEmsCorj/YXA81kGMOKgaRhlLdMpFx5iYsnaUDVwTIl9AfnLBkQKjoW
ONqdPtseHx/3l0DYzsUoubm/C9QC9PPvF0dsPafrnVwL/85FLHA+/76tXgy+S0zHn+e326KS/l5WlxO4jpLHXfRoqp1NfXuwwol+
2607Ya5P1iDXn/uXqyCrG/j9JeKHB7IM0T5NYwRXbVpS28wy5vWb2TkAS24FLGz/GA+TABE2U2A7dYuZKQCEKGFBv4Pd8pHao1T+
mkmbph7a+e5+vRPfyWW+XLX/so2SOH9CyvLdbqrA7TYdlCLqz5SAgfLkp+RxLTlwXsqtAPeMSDgrvpSzpSVLjFAVQLOcychUjeoZ
u1h5mAxMgVy8VGXkBVBA+1xWN8Z1wh5uHLRpa8BYf9hvDujeONSDOWwDYYyRT2YK7xRhnwC4gVTYnyZj+aiFlTFvSwsXV36UnzMJ
QWUJy8yM7x4zIZLvjMeEYHsRY99liNOZsjJQpeypqW++OBEo6UNNVVurmOyLykA94DAmrhnefBtcJ3/80AnpH08SJ6pPvSsmYD9w
ggJ8AaRXuaZ8exwpI6NMYI3sVb8y742iTMyjHIJQDrnf33tlTih36pqR4fVdUMURc/sL52Y4iHtDQ4XjqfJbkefS9kXr3ME/OGNP
Iz7IvYJd30PsLXEwUM38l8ge10IJ0GcpX/47elqLZOH8TWVLqgPe0f9xW9KMTKJ22wivPU25PmJmpimRFHHxashrVt0cvgvhciOc
v6T3qbxz3p0R2rzqsAdS88RVCTC+ro9wX4xo/6AWody7BeGNsdamwfjtdHfan79lN9jEArD12TDabhm9ybr2od29/eCNYSYeBOWA
cMS8uY5pkCunLEZIXp37XbwuqpKELE2qtri3JkXbDrqtiyjx+jtL2cfKQPFTovlBCppXBefCOUF3oRxvYhnlxaLJpGZ/whvTCs2Z
4YCSDjCtozrnLhRDJh3RoIZW1A0RIzAo+xxnN0R0yq2FXArbvAW7iM8a2FsXH8GA5QrXYHbA2luCpDp20bkO1F7lkjrRdpulz2JV
Grr73epRGC9C0rcfaa34GQ1ROD/oB8oTtWGhiigpOrYiUxsLvehpummwSd/Hu+1q86TSD8ae2P3p/TL/9tNPf+6Esz5ZI1p/7l08
wXqCuS5HFIMxvcLx5dvikjECM4d1OaGkv2v6/FAmt0IZM1C7RhJw5L+NwdwpWozgGxDQKHYDFLypUdyjYX55SnfryizGyXMaL4Xq
yftVbKWMMcKDVjYy7X7Lb4OHgYLmGyvrNHksq6X/lD5HzufoPl+cO+v88poXYqOpqjbCa+iDFI7qRuMNm7/+H7pwA7xYhQEA"""

    RUN_CONFIG_GZ_B64 = """\
H4sIAJCn7GkC/22QwU7EMAxE7/sVVa/QTRpVK+iZT4ATQpFJvN2sUickaekK8e+4XeCAOHre2DPyx66q6pjC7Cymuq/qEJHA1ber
PgaLfhWHWJouNKOjb/IKxZxWIp4ypiwsXoDEQzDTiFSySBhDFpFRIPACfITFzY0JY8TiigskcGHsrvY8gvd6O7o/84q/psyQHDDn
oGeet9yM3hFunGfOQSj6OPG6Wv5Tu181grWOhj+mtwnz2kdz6uWHmcQdDXh9dOht1uWEpIHyO/+IHS9buwEJExS0ms9MxazvUFId
Gtk1Sj0q2bd3vTrsVdu1992NlL2U9e7zC8xiuk5yAQAA"""

    def decode_jsonl(payload: str):
        text = gzip.decompress(base64.b64decode(payload)).decode()
        return [json.loads(line) for line in text.splitlines() if line.strip()]

    batch_examples = decode_jsonl(embedded_batch_data_gz_b64)
    result_rows = decode_jsonl(embedded_results_data_gz_b64)
    run_config = json.loads(gzip.decompress(base64.b64decode(embedded_run_config_gz_b64)).decode())
    return batch_examples, result_rows, run_config, run_name


@app.cell
def __(defaultdict):
    variant_order = [
        "baseline",
        "repeat_full_2x",
        "repeat_full_4x",
        "padding",
        "repeat_question_only",
        "critical_fields_then_answer",
    ]
    variant_labels = {
        "baseline": "Baseline",
        "repeat_full_2x": "Repeat full prompt 2x",
        "repeat_full_4x": "Repeat full prompt 4x",
        "padding": "Padding control",
        "repeat_question_only": "Repeat question only",
        "critical_fields_then_answer": "Critical fields then answer",
    }
    family_labels = {
        "all": "All tasks",
        "retrieval": "Retrieval",
        "between": "Between items",
        "science": "Science MCQ",
        "critical-detail": "Critical detail",
    }
    subtype_labels = {
        "all": "All subtypes",
        "negation": "Negation",
        "date": "Date",
        "number": "Number",
        "unit": "Unit",
        "language": "Language",
        "entity": "Entity",
    }
    outcome_labels = {
        "all": "All",
        "helped": "Helped vs baseline",
        "hurt": "Hurt vs baseline",
        "unchanged": "Unchanged vs baseline",
    }

    def normalize(text: str) -> str:
        cleaned = "".join(character for character in text.lower() if character.isalnum() or character.isspace())
        return " ".join(cleaned.split())

    def truncate(text: str, limit: int = 60) -> str:
        compact = " ".join(str(text).split())
        return compact if len(compact) <= limit else f"{compact[:limit - 1]}..."

    def transform_prompt(sample: dict[str, object], variant: str) -> str:
        prompt = str(sample["prompt"]).strip()
        question = str(sample["question"]).strip()
        if variant == "baseline":
            return prompt
        if variant == "repeat_full_2x":
            return f"{prompt}\n\n{prompt}"
        if variant == "repeat_full_4x":
            return f"{prompt}\n\n{prompt}\n\n{prompt}\n\n{prompt}"
        if variant == "padding":
            return f"{prompt}\n\n{'.' * len(prompt)}"
        if variant == "repeat_question_only":
            return (
                f"{prompt}\n\n"
                "Repeat only the question before answering:\n"
                f"{question}"
            )
        if variant == "critical_fields_then_answer":
            return (
                f"{prompt}\n\n"
                "Before answering, identify the critical details needed to answer correctly. "
                "Then respond in exactly this format:\n"
                "Critical details: <short comma-separated list>\n"
                "Final answer: <answer>"
            )
        raise ValueError(f"Unknown variant: {variant}")

    def family_matches(sample: dict[str, object], family: str) -> bool:
        return family == "all" or str(sample["task_family"]) == family

    def subtype_matches(sample: dict[str, object], family: str, subtype: str) -> bool:
        if subtype == "all":
            return True
        if family not in {"all", "critical-detail"}:
            return True
        return str(sample.get("detail_subtype") or "") == subtype

    def slice_matches(sample: dict[str, object], family: str, subtype: str) -> bool:
        return family_matches(sample, family) and subtype_matches(sample, family, subtype)

    def build_summary(rows: list[dict[str, object]]) -> list[dict[str, object]]:
        grouped_rows: dict[str, list[dict[str, object]]] = defaultdict(list)
        for row in rows:
            grouped_rows[str(row["variant"])].append(row)

        summary_rows = []
        for variant in variant_order:
            variant_rows = grouped_rows.get(variant, [])
            if not variant_rows:
                continue
            total_count = len(variant_rows)
            correct_count = sum(1 for row in variant_rows if bool(row["correct"]))
            summary_rows.append(
                {
                    "variant": variant,
                    "label": variant_labels[variant],
                    "accuracy": correct_count / total_count,
                    "correct_count": correct_count,
                    "total_count": total_count,
                    "avg_input_tokens": sum(float(row["input_tokens"]) for row in variant_rows) / total_count,
                    "avg_output_tokens": sum(float(row["output_tokens"]) for row in variant_rows) / total_count,
                    "avg_latency_ms": sum(float(row["latency_ms"]) for row in variant_rows) / total_count,
                }
            )
        return summary_rows

    return (
        build_summary,
        family_labels,
        normalize,
        outcome_labels,
        slice_matches,
        subtype_labels,
        transform_prompt,
        truncate,
        variant_labels,
        variant_order,
    )


@app.cell
def __(batch_examples, defaultdict, normalize, result_rows, variant_order):
    sample_lookup = {str(sample["sample_id"]): sample for sample in batch_examples}
    rows_by_sample: dict[str, dict[str, dict[str, object]]] = defaultdict(dict)
    for result_row in result_rows:
        rows_by_sample[str(result_row["sample_id"])][str(result_row["variant"])] = result_row

    def outcome_vs_repeat2(sample_id: str) -> str:
        sample_rows = rows_by_sample.get(sample_id, {})
        baseline_row = sample_rows.get("baseline")
        repeat_row = sample_rows.get("repeat_full_2x")
        if baseline_row is None or repeat_row is None:
            return "unchanged"
        baseline_correct = bool(baseline_row["correct"])
        repeat_correct = bool(repeat_row["correct"])
        if (not baseline_correct) and repeat_correct:
            return "helped"
        if baseline_correct and (not repeat_correct):
            return "hurt"
        return "unchanged"

    default_hook_id = "retrieval-003" if "retrieval-003" in sample_lookup else next(iter(sample_lookup))
    hook_rows = rows_by_sample[default_hook_id]
    hook_sample = sample_lookup[default_hook_id]
    return default_hook_id, hook_rows, hook_sample, outcome_vs_repeat2, rows_by_sample, sample_lookup


@app.cell
def __(family_labels, mo):
    family_picker = mo.ui.dropdown(
        options={label: key for key, label in family_labels.items()},
        value="All tasks",
        label="Task family",
        full_width=True,
    )
    return family_picker


@app.cell
def __(family_picker, mo, subtype_labels):
    if family_picker.value in {"all", "critical-detail"}:
        subtype_options = {label: key for key, label in subtype_labels.items()}
        subtype_value = "All subtypes"
    else:
        subtype_options = {"All subtypes": "all"}
        subtype_value = "All subtypes"

    subtype_picker = mo.ui.dropdown(
        options=subtype_options,
        value=subtype_value,
        label="Detail subtype",
        full_width=True,
    )
    return subtype_picker


@app.cell
def __(batch_examples, family_picker, mo, outcome_labels, result_rows, subtype_picker):
    outcome_rows_by_sample = {}
    for outcome_row in result_rows:
        outcome_rows_by_sample.setdefault(str(outcome_row["sample_id"]), {})[str(outcome_row["variant"])] = outcome_row

    picker_family = family_picker.value
    picker_subtype = subtype_picker.value

    def sample_in_scope(sample: dict[str, object]) -> bool:
        sample_family = str(sample["task_family"])
        sample_subtype = str(sample.get("detail_subtype") or "")
        if picker_family != "all" and sample_family != picker_family:
            return False
        if picker_family in {"all", "critical-detail"} and picker_subtype != "all":
            return sample_subtype == picker_subtype
        return True

    outcome_counts = {"helped": 0, "hurt": 0, "unchanged": 0}
    for batch_sample in batch_examples:
        if not sample_in_scope(batch_sample):
            continue
        outcome_sample_rows = outcome_rows_by_sample.get(str(batch_sample["sample_id"]), {})
        outcome_baseline_row = outcome_sample_rows.get("baseline")
        outcome_repeat2_row = outcome_sample_rows.get("repeat_full_2x")
        if outcome_baseline_row is None or outcome_repeat2_row is None:
            continue
        outcome_baseline_correct = bool(outcome_baseline_row["correct"])
        outcome_repeat2_correct = bool(outcome_repeat2_row["correct"])
        if (not outcome_baseline_correct) and outcome_repeat2_correct:
            outcome_counts["helped"] += 1
        elif outcome_baseline_correct and (not outcome_repeat2_correct):
            outcome_counts["hurt"] += 1
        else:
            outcome_counts["unchanged"] += 1

    options = {f"{outcome_labels['all']} ({sum(outcome_counts.values())})": "all"}
    for key in ("helped", "hurt", "unchanged"):
        count = outcome_counts[key]
        if count > 0:
            options[f"{outcome_labels[key]} ({count})"] = key

    outcome_picker = mo.ui.dropdown(
        options=options,
        value=next(iter(options)),
        label="Example outcome vs baseline (repeat 2x)",
        full_width=True,
    )
    return outcome_counts, outcome_picker


@app.cell
def __(family_picker, mo, subtype_picker):
    slice_control_row = mo.hstack([family_picker, subtype_picker], widths="equal", gap=0.4)
    return slice_control_row


@app.cell
def __(family_labels, selected_family, selected_subtype, subtype_labels):
    family_text = family_labels[selected_family]
    if selected_family in {"all", "critical-detail"} and selected_subtype != "all":
        slice_hint_text = (
            "Filtered by "
            "<a href='#slice-controls'>top slice controls</a>: "
            f"<strong>{family_text} / {subtype_labels[selected_subtype]}</strong>."
        )
    else:
        slice_hint_text = (
            "Filtered by "
            "<a href='#slice-controls'>top slice controls</a>: "
            f"<strong>{family_text}</strong>."
        )
    return slice_hint_text


@app.cell
def __(batch_examples, build_summary, family_picker, outcome_picker, outcome_vs_repeat2, result_rows, sample_lookup, slice_matches, subtype_picker):
    selected_family = family_picker.value
    selected_subtype = subtype_picker.value
    selected_outcome = outcome_picker.value

    slice_examples = [
        sample
        for sample in batch_examples
        if slice_matches(sample, selected_family, selected_subtype)
    ]
    slice_rows = [
        row
        for row in result_rows
        if slice_matches(sample_lookup[str(row["sample_id"])], selected_family, selected_subtype)
    ]
    summary_rows = build_summary(slice_rows)

    filtered_examples = []
    for sample_item in slice_examples:
        sample_key = str(sample_item["sample_id"])
        outcome = outcome_vs_repeat2(sample_key)
        if selected_outcome == "all" or outcome == selected_outcome:
            filtered_examples.append(sample_item)

    return filtered_examples, selected_family, selected_outcome, selected_subtype, slice_examples, slice_rows, summary_rows


@app.cell
def __(family_labels, filtered_examples, mo, outcome_counts, outcome_labels, selected_family, selected_outcome, selected_subtype, subtype_labels):
    outcome_text = outcome_labels[selected_outcome]

    if selected_outcome == "all":
        selection_note = f"Showing `{len(filtered_examples)}` examples from this slice."
    elif selected_outcome == "helped":
        selection_note = (
            f"Showing the `{len(filtered_examples)}` examples where `repeat_full_2x` fixes a baseline miss."
        )
    elif selected_outcome == "hurt":
        selection_note = (
            f"Showing the `{len(filtered_examples)}` examples where `repeat_full_2x` regresses against baseline."
        )
    else:
        selection_note = (
            f"Showing the `{len(filtered_examples)}` examples where `repeat_full_2x` behaves the same as baseline."
        )

    filter_note = mo.callout(
        mo.md(
            f"""
            {selection_note}

            The `Outcome filter` compares `repeat_full_2x` against `baseline` and narrows this inspect section by limiting which examples can be selected. The strategy table and detail tabs then update from the selected example. It does **not** change the aggregate charts. In this slice: helped `{outcome_counts['helped']}`, hurt `{outcome_counts['hurt']}`, unchanged `{outcome_counts['unchanged']}`.
            """
        ),
        kind="neutral",
    )
    return filter_note


@app.cell
def __(default_hook_id, filtered_examples, mo):
    if filtered_examples:
        example_options = {
            f"{sample['sample_id']} | {sample['question']}": sample["sample_id"]
            for sample in filtered_examples
        }
        default_label = next(
            (label for label, value in example_options.items() if value == default_hook_id),
            next(iter(example_options)),
        )
        example_picker = mo.ui.dropdown(
            options=example_options,
            value=default_label,
            label="Example",
            searchable=True,
            full_width=True,
        )
    else:
        example_picker = mo.ui.dropdown(
            options={"No matching examples": "__none__"},
            value="No matching examples",
            label="Example",
            full_width=True,
        )
    return example_picker


@app.cell
def __(example_picker, filter_note, mo, outcome_picker):
    inspect_control_stack = mo.vstack(
        [
            mo.hstack([outcome_picker, example_picker], widths=[1, 2], gap=0.4),
            filter_note,
        ],
        gap=0.3,
    )
    return inspect_control_stack


@app.cell
def __(example_picker, filtered_examples, rows_by_sample):
    if example_picker.value == "__none__":
        selected_example = None
        selected_rows = []
    else:
        selected_example = next(sample for sample in filtered_examples if sample["sample_id"] == example_picker.value)
        selected_rows = [
            rows_by_sample[str(selected_example["sample_id"])][variant]
            for variant in rows_by_sample[str(selected_example["sample_id"])].keys()
        ]
    return selected_example, selected_rows


@app.cell
def __(go, mo, summary_rows):
    if not summary_rows:
        accuracy_chart = mo.md("No slice data for the current filters.")
    else:
        bar_figure = go.Figure(
            data=[
                go.Bar(
                    x=[row["label"] for row in summary_rows],
                    y=[float(row["accuracy"]) * 100 for row in summary_rows],
                    text=[f"{float(row['accuracy']) * 100:.1f}%" for row in summary_rows],
                    textposition="outside",
                    marker_color=["#94a3b8", "#2563eb", "#0f172a", "#64748b", "#f59e0b", "#059669"],
                    hovertemplate=(
                        "<b>%{x}</b><br>"
                        "Accuracy: %{y:.1f}%<br>"
                        "<extra></extra>"
                    ),
                )
            ]
        )
        bar_figure.update_layout(
            height=360,
            margin={"l": 20, "r": 20, "t": 30, "b": 20},
            yaxis_title="Accuracy (%)",
            xaxis_title="",
        )
        accuracy_chart = bar_figure
    return accuracy_chart


@app.cell
def __(go, mo, summary_rows):
    if not summary_rows:
        tradeoff_plot = mo.md("No tradeoff plot for the current filters.")
    else:
        scatter_figure = go.Figure(
            data=[
                go.Scatter(
                    x=[float(row["avg_input_tokens"]) for row in summary_rows],
                    y=[float(row["accuracy"]) * 100 for row in summary_rows],
                    mode="markers+text",
                    text=[row["label"] for row in summary_rows],
                    textposition="top center",
                    marker={
                        "size": [14 + float(row["avg_output_tokens"]) * 0.45 for row in summary_rows],
                        "color": [float(row["avg_latency_ms"]) for row in summary_rows],
                        "colorscale": "Viridis",
                        "showscale": True,
                        "colorbar": {"title": "Latency ms"},
                        "line": {"width": 1, "color": "#0f172a"},
                    },
                    hovertemplate=(
                        "<b>%{text}</b><br>"
                        "Accuracy: %{y:.1f}%<br>"
                        "Avg input tokens: %{x:.1f}<br>"
                        "Avg latency: %{marker.color:.1f} ms<br>"
                        "<extra></extra>"
                    ),
                )
            ]
        )
        scatter_figure.update_layout(
            title="Accuracy vs prompt cost",
            height=420,
            margin={"l": 20, "r": 20, "t": 60, "b": 20},
            xaxis_title="Average input tokens",
            yaxis_title="Accuracy (%)",
        )
        tradeoff_plot = scatter_figure
    return tradeoff_plot


@app.cell
def __(go, mo, result_rows, selected_family, selected_subtype, subtype_labels, variant_labels, variant_order):
    if selected_family not in {"all", "critical-detail"}:
        heatmap_plot = mo.md("Heatmap appears for `All tasks` and `Critical detail`.")
    else:
        subtypes = ["negation", "date", "number", "unit", "language", "entity"]
        filtered_rows = []
        for critical_row_item in result_rows:
            if str(critical_row_item.get("task_family")) != "critical-detail":
                continue
            if selected_subtype != "all" and str(critical_row_item.get("detail_subtype")) != selected_subtype:
                continue
            filtered_rows.append(critical_row_item)

        if not filtered_rows:
            heatmap_plot = mo.md("No critical-detail rows for the current subtype.")
        else:
            z_values = []
            y_labels = []
            for subtype_key in subtypes:
                subtype_rows = [detail_row for detail_row in filtered_rows if str(detail_row.get("detail_subtype")) == subtype_key]
                if not subtype_rows:
                    continue
                y_labels.append(subtype_labels[subtype_key])
                variant_scores = []
                for strategy_key in variant_order:
                    variant_rows = [detail_row for detail_row in subtype_rows if str(detail_row["variant"]) == strategy_key]
                    if variant_rows:
                        variant_scores.append(
                            sum(1 for detail_row in variant_rows if bool(detail_row["correct"])) / len(variant_rows)
                        )
                    else:
                        variant_scores.append(None)
                z_values.append(variant_scores)

            heatmap_figure = go.Figure(
                data=[
                    go.Heatmap(
                        z=z_values,
                        x=[variant_labels[strategy_key] for strategy_key in variant_order],
                        y=y_labels,
                        colorscale="Blues",
                        zmin=0,
                        zmax=1,
                        text=[[f"{value * 100:.0f}%" if value is not None else "" for value in value_row] for value_row in z_values],
                        texttemplate="%{text}",
                        hovertemplate="Subtype: %{y}<br>Strategy: %{x}<br>Accuracy: %{z:.2f}<extra></extra>",
                    )
                ]
            )
            heatmap_figure.update_layout(
                title="Critical-detail accuracy by subtype",
                height=360,
                margin={"l": 20, "r": 20, "t": 60, "b": 20},
            )
            heatmap_plot = heatmap_figure
    return heatmap_plot


@app.cell
def __(slice_examples, rows_by_sample, variant_labels, variant_order):
    cluster_name_map = {
        "111111": "Stable correct",
        "011001": "Repetition rescue",
        "011011": "Rescue plus question-only",
        "011000": "2x-only rescue",
        "111101": "Question-only brittle",
        "110111": "4x regression",
        "111110": "Critical-fields regression",
        "101111": "2x regression",
        "111000": "Extensions brittle",
    }

    behavior_cluster_rows = []
    grouped_clusters = {}
    for cluster_sample in slice_examples:
        cluster_sample_id = str(cluster_sample["sample_id"])
        cluster_sample_rows = rows_by_sample.get(cluster_sample_id, {})
        if not cluster_sample_rows:
            continue
        pattern_key = "".join("1" if bool(cluster_sample_rows[variant]["correct"]) else "0" for variant in variant_order)
        cluster_name = cluster_name_map.get(pattern_key, f"Mixed pattern {pattern_key}")
        grouped_clusters.setdefault(pattern_key, {"name": cluster_name, "items": []})
        grouped_clusters[pattern_key]["items"].append(cluster_sample)

    for pattern_key, cluster_info in grouped_clusters.items():
        example_ids = [str(item["sample_id"]) for item in cluster_info["items"]]
        behavior_cluster_rows.append(
            {
                "pattern": pattern_key,
                "name": cluster_info["name"],
                "count": len(cluster_info["items"]),
                "example_ids": example_ids,
                "variant_values": [int(char) for char in pattern_key],
            }
        )

    behavior_cluster_rows = sorted(
        behavior_cluster_rows,
        key=lambda item: (-int(item["count"]), str(item["name"]), str(item["pattern"])),
    )
    return behavior_cluster_rows


@app.cell
def __(go, mo, slice_examples, rows_by_sample):
    baseline_wrong_repeat2_wrong = 0
    baseline_wrong_repeat2_correct = 0
    baseline_correct_repeat2_wrong = 0
    baseline_correct_repeat2_correct = 0

    for sankey_sample in slice_examples:
        sankey_sample_rows = rows_by_sample.get(str(sankey_sample["sample_id"]), {})
        sankey_baseline_row = sankey_sample_rows.get("baseline")
        sankey_repeat2_row = sankey_sample_rows.get("repeat_full_2x")
        if sankey_baseline_row is None or sankey_repeat2_row is None:
            continue
        sankey_baseline_correct = bool(sankey_baseline_row["correct"])
        sankey_repeat2_correct = bool(sankey_repeat2_row["correct"])
        if (not sankey_baseline_correct) and (not sankey_repeat2_correct):
            baseline_wrong_repeat2_wrong += 1
        elif (not sankey_baseline_correct) and sankey_repeat2_correct:
            baseline_wrong_repeat2_correct += 1
        elif sankey_baseline_correct and (not sankey_repeat2_correct):
            baseline_correct_repeat2_wrong += 1
        else:
            baseline_correct_repeat2_correct += 1

    flow_values = [
        baseline_wrong_repeat2_wrong,
        baseline_wrong_repeat2_correct,
        baseline_correct_repeat2_wrong,
        baseline_correct_repeat2_correct,
    ]

    if sum(flow_values) == 0:
        repeat2_flow_plot = mo.md("No Sankey flow for the current slice.")
    else:
        sankey_figure = go.Figure(
            data=[
                go.Sankey(
                    arrangement="snap",
                    node={
                        "label": [
                            "Baseline wrong",
                            "Baseline correct",
                            "Repeat 2x wrong",
                            "Repeat 2x correct",
                        ],
                        "pad": 20,
                        "thickness": 18,
                        "color": ["#fecaca", "#bbf7d0", "#fecaca", "#bbf7d0"],
                        "line": {"color": "#0f172a", "width": 0.6},
                    },
                    link={
                        "source": [0, 0, 1, 1],
                        "target": [2, 3, 2, 3],
                        "value": flow_values,
                        "color": ["#fca5a5", "#86efac", "#fda4af", "#4ade80"],
                        "hovertemplate": "%{source.label} -> %{target.label}<br>Examples: %{value}<extra></extra>",
                    },
                )
            ]
        )
        sankey_figure.update_layout(
            title="What repeat 2x changes relative to baseline",
            height=360,
            margin={"l": 20, "r": 20, "t": 60, "b": 20},
            font={"size": 14},
        )
        repeat2_flow_plot = sankey_figure
    return repeat2_flow_plot


@app.cell
def __(behavior_cluster_rows, go, mo, variant_labels, variant_order):
    if not behavior_cluster_rows:
        behavior_cluster_heatmap = mo.md("No behavior clusters for the current slice.")
    else:
        heatmap_y_labels = [
            f"{cluster_row['name']} (n={cluster_row['count']})"
            for cluster_row in behavior_cluster_rows
        ]
        heatmap_z_values = [cluster_row["variant_values"] for cluster_row in behavior_cluster_rows]
        heatmap_text_values = [
            ["✓" if value == 1 else "×" for value in cluster_row["variant_values"]]
            for cluster_row in behavior_cluster_rows
        ]

        cluster_heatmap_figure = go.Figure(
            data=[
                go.Heatmap(
                    z=heatmap_z_values,
                    x=[variant_labels[variant_key] for variant_key in variant_order],
                    y=heatmap_y_labels,
                    colorscale=[[0.0, "#fee2e2"], [0.5, "#fee2e2"], [0.5, "#dcfce7"], [1.0, "#dcfce7"]],
                    zmin=0,
                    zmax=1,
                    text=heatmap_text_values,
                    texttemplate="%{text}",
                    hovertemplate="Cluster: %{y}<br>Strategy: %{x}<br>Correct: %{text}<extra></extra>",
                )
            ]
        )
        cluster_heatmap_figure.update_layout(
            title="Behavior clusters by correctness pattern",
            height=max(300, 88 + 52 * len(behavior_cluster_rows)),
            margin={"l": 20, "r": 20, "t": 60, "b": 20},
        )
        behavior_cluster_heatmap = cluster_heatmap_figure
    return behavior_cluster_heatmap


@app.cell
def __(behavior_cluster_rows, mo):
    def cluster_tone(cluster_name: str) -> str:
        if "rescue" in cluster_name.lower():
            return "success"
        if "regression" in cluster_name.lower() or "brittle" in cluster_name.lower():
            return "warn"
        return "neutral"

    def render_cluster_card(cluster_name: str, count: int, pattern: str, example_ids: list[str], tone: str) -> object:
        if tone == "success":
            border = "#22c55e"
            bg = "#f0fdf4"
            count_bg = "#dcfce7"
            count_fg = "#166534"
        elif tone == "warn":
            border = "#f59e0b"
            bg = "#fffbeb"
            count_bg = "#fef3c7"
            count_fg = "#92400e"
        else:
            border = "#94a3b8"
            bg = "#f8fafc"
            count_bg = "#e2e8f0"
            count_fg = "#334155"

        visible_examples = example_ids[:3]
        extra_count = max(0, len(example_ids) - len(visible_examples))
        chips_html = "".join(
            f'<span style="display:inline-block; margin: 0 8px 8px 0; padding: 5px 9px; border-radius: 999px; background: white; border: 1px solid #cbd5e1; font-size: 0.86rem; font-family: ui-monospace, SFMono-Regular, Menlo, monospace;">{sample_id}</span>'
            for sample_id in visible_examples
        )
        if extra_count:
            chips_html += (
                f'<span style="display:inline-block; margin: 0 8px 8px 0; padding: 5px 9px; border-radius: 999px; background: white; border: 1px dashed #cbd5e1; font-size: 0.86rem; color: #475569;">+{extra_count} more</span>'
            )

        strategy_keys = ["B", "2x", "4x", "Pad", "Q", "CF"]
        fingerprint_html = ""
        for short_label, value in zip(strategy_keys, pattern):
            is_correct = value == "1"
            chip_bg = "#dcfce7" if is_correct else "#fee2e2"
            chip_fg = "#166534" if is_correct else "#991b1b"
            chip_symbol = "✓" if is_correct else "×"
            fingerprint_html += (
                f'<span style="display:inline-flex; align-items:center; gap: 6px; margin: 0 8px 8px 0; padding: 5px 9px; border-radius: 999px; background: {chip_bg}; color: {chip_fg}; font-size: 0.82rem; font-weight: 700;">'
                f'<span>{short_label}</span><span>{chip_symbol}</span></span>'
            )

        return mo.md(
            f"""
<div style="border: 2px solid {border}; border-radius: 16px; background: {bg}; padding: 18px; min-height: 190px; display: flex; flex-direction: column; justify-content: space-between;">
  <div>
    <div style="display:flex; align-items:flex-start; justify-content:space-between; gap: 12px;">
      <div style="font-size: 1.05rem; font-weight: 800; color: #0f172a; line-height: 1.25;">{cluster_name}</div>
      <span style="display:inline-block; white-space:nowrap; padding: 5px 10px; border-radius: 999px; background: {count_bg}; color: {count_fg}; font-size: 0.82rem; font-weight: 700;">{count} example{'s' if count != 1 else ''}</span>
    </div>
    <div style="margin-top: 12px; font-size: 0.78rem; font-weight: 700; letter-spacing: 0.04em; text-transform: uppercase; color: #64748b;">Strategy fingerprint</div>
    <div style="margin-top: 8px;">{fingerprint_html}</div>
  </div>
  <div style="margin-top: 16px;">
    <div style="font-size: 0.78rem; font-weight: 700; letter-spacing: 0.04em; text-transform: uppercase; color: #64748b; margin-bottom: 8px;">Representative examples</div>
    <div>{chips_html}</div>
  </div>
</div>
"""
        )

    cluster_cards = []
    for cluster_row in behavior_cluster_rows:
        cluster_cards.append(
            render_cluster_card(
                cluster_name=str(cluster_row["name"]),
                count=int(cluster_row["count"]),
                pattern=str(cluster_row["pattern"]),
                example_ids=[str(sample_id) for sample_id in cluster_row["example_ids"]],
                tone=cluster_tone(str(cluster_row["name"])),
            )
        )

    if not cluster_cards:
        behavior_cluster_cards = mo.md("No cluster cards for the current slice.")
    else:
        card_rows = []
        for start_index in range(0, len(cluster_cards), 3):
            card_rows.append(
                mo.hstack(cluster_cards[start_index : start_index + 3], widths="equal", gap=0.35)
            )
        behavior_cluster_cards = mo.vstack(card_rows, gap=0.35)
    return behavior_cluster_cards


@app.cell
def __(mo):
    behavior_map_note = mo.callout(
        mo.vstack(
            [
                mo.md(
                    "These views follow the current task family and subtype, but they ignore the example-only outcome filter."
                ),
                mo.md(
                    "- The Sankey shows how examples move from **Baseline** to **Repeat full prompt 2x**.\n"
                    "- The cluster cards group examples that share the same behavior across all six strategies.\n"
                    "- Green means a strategy gets that pattern right; red means it misses."
                ),
                mo.md(
                    "Legend: **B** Baseline, **2x** Repeat full prompt 2x, **4x** Repeat full prompt 4x, **Pad** Padding control, **Q** Repeat question only, **CF** Critical fields then answer."
                ),
            ],
            gap=0.2,
        ),
        kind="neutral",
    )
    return behavior_map_note


@app.cell
def __(mo):
    behavior_context_block = mo.md(
        """
        The paper summarizes results at the benchmark level. This notebook adds an example-level view so you can see *how* the aggregate gains happen. The Sankey focuses on the paper's main practical comparison, `baseline` versus `repeat_full_2x`, while the cluster view groups examples by their full six-strategy correctness pattern.

        This behavior map is **our extension**, not a figure from the paper. Its job is to separate stable examples from genuine rescue cases and from the rare regressions.
        """
    )
    return behavior_context_block


@app.cell
def __(comparison_table):
    if hasattr(comparison_table, "value") and comparison_table.value:
        selected_variant = comparison_table.value[0]["variant"]
    else:
        selected_variant = "repeat_full_2x"
    return selected_variant


@app.cell
def __(mo, selected_rows, summary_rows, truncate, variant_labels, variant_order):
    accuracy_lookup = {str(row["variant"]): row for row in summary_rows}
    if not selected_rows:
        comparison_table = mo.md("No example rows for the current filters.")
    else:
        sorted_rows = sorted(
            selected_rows,
            key=lambda row: variant_order.index(str(row["variant"])) if str(row["variant"]) in variant_order else 99,
        )
        table_rows = []
        for selected_row_item in sorted_rows:
            variant_key = str(selected_row_item["variant"])
            summary_row = accuracy_lookup.get(variant_key)
            table_rows.append(
                {
                    "variant": variant_key,
                    "strategy": variant_labels.get(variant_key, variant_key),
                    "slice_acc": f"{float(summary_row['accuracy']) * 100:.1f}%" if summary_row else "n/a",
                    "parsed_answer": truncate(selected_row_item.get("parsed_prediction", selected_row_item["prediction"])),
                    "correct": "yes" if bool(selected_row_item["correct"]) else "no",
                    "tokens": f"{selected_row_item['input_tokens']} / {selected_row_item['output_tokens']}",
                    "latency_ms": round(float(selected_row_item["latency_ms"]), 0),
                }
            )
        row_is_correct = {
            str(index): table_rows[index]["correct"] == "yes"
            for index in range(len(table_rows))
        }
        default_selection = [
            next((index for index, table_row in enumerate(table_rows) if table_row["variant"] == "repeat_full_2x"), 0)
        ]

        def style_cell(row_id, _column_name, _value):
            if row_is_correct.get(str(row_id), False):
                return {
                    "backgroundColor": "#f0fdf4",
                    "color": "#14532d",
                }
            return {}

        comparison_table = mo.ui.table(
            table_rows,
            selection="single",
            initial_selection=default_selection,
            pagination=False,
            show_data_types=False,
            show_download=False,
            wrapped_columns=["parsed_answer"],
            freeze_columns_left=["strategy"],
            label="Click a row to inspect that strategy",
            max_height=240,
            style_cell=style_cell,
        )
    return comparison_table


@app.cell
def __(comparison_table, mo, selected_rows, variant_labels):
    selected_table_rows = comparison_table.value if hasattr(comparison_table, "value") and comparison_table.value else []
    selected_table_variant = selected_table_rows[0]["variant"] if selected_table_rows else "repeat_full_2x"
    matching_row = next((row for row in selected_rows if row["variant"] == selected_table_variant), None)
    example_baseline_row = next((row for row in selected_rows if row["variant"] == "baseline"), None)

    if matching_row is None:
        example_note = mo.callout("No selected strategy for the current example.", kind="neutral")
    elif example_baseline_row is None or matching_row["variant"] == "baseline":
        example_note = mo.callout(
            f"Viewing `{variant_labels.get(str(matching_row['variant']), str(matching_row['variant']))}` on this example.",
            kind="neutral",
        )
    elif bool(matching_row["correct"]) and not bool(example_baseline_row["correct"]):
        example_note = mo.callout("This strategy fixes a baseline miss on the selected example.", kind="success")
    elif not bool(matching_row["correct"]) and bool(example_baseline_row["correct"]):
        example_note = mo.callout("This strategy hurts the selected example relative to baseline.", kind="warn")
    else:
        example_note = mo.callout("This strategy behaves the same as baseline on the selected example.", kind="neutral")
    return example_note


@app.cell
def __(mo, selected_example, selected_rows, selected_variant, transform_prompt, variant_labels):
    if selected_example is None:
        detail_tabs = mo.md("No example selected.")
    else:
        selected_row = next((row for row in selected_rows if row["variant"] == selected_variant), None)
        transformed_prompt = transform_prompt(selected_example, selected_variant)
        prompt_panel = mo.md(
            "\n".join(
                [
                    f"**Question**: {selected_example['question']}",
                    "",
                    "**Original prompt**",
                    "```text",
                    str(selected_example["prompt"]).strip(),
                    "```",
                    "",
                    "**Transformed prompt**",
                    "```text",
                    transformed_prompt,
                    "```",
                ]
            )
        )

        if selected_row is None:
            response_panel = mo.md("No model response for this strategy.")
        else:
            response_panel = mo.md(
                "\n".join(
                    [
                        f"**Strategy**: `{variant_labels.get(str(selected_row['variant']), str(selected_row['variant']))}`",
                        f"**Parsed answer**: `{selected_row['parsed_prediction']}`",
                        f"**Gold**: `{selected_row['gold']}`",
                        f"**Correct**: `{selected_row['correct']}`",
                        f"**Input tokens**: `{selected_row['input_tokens']}`",
                        f"**Output tokens**: `{selected_row['output_tokens']}`",
                        f"**Latency**: `{selected_row['latency_ms']}` ms",
                        "",
                        "**Raw response**",
                        "```text",
                        str(selected_row["prediction"]),
                        "```",
                    ]
                )
            )

        task_panel = mo.md(
            "\n".join(
                [
                    f"**Sample**: `{selected_example['sample_id']}`",
                    f"**Task family**: `{selected_example['task_family']}`",
                    f"**Detail subtype**: `{selected_example.get('detail_subtype') or 'n/a'}`",
                    f"**Task type**: `{selected_example['task_type']}`",
                    f"**Gold answer**: `{selected_example['gold']}`",
                    f"**Tags**: `{', '.join(selected_example['tags'])}`",
                ]
            )
        )
        detail_tabs = mo.ui.tabs(
            {
                "Prompt": prompt_panel,
                "Response": response_panel,
                "Task": task_panel,
            },
            value="Response",
            label="Detail view",
        )
    return detail_tabs


@app.cell
def __(hook_rows, hook_sample, mo):
    summary_baseline_row = hook_rows.get("baseline")
    summary_repeat2_row = hook_rows.get("repeat_full_2x")
    summary_padding_row = hook_rows.get("padding")

    question_text = str(hook_sample["question"])
    gold_text = str(hook_sample["gold"])
    baseline_answer = summary_baseline_row["parsed_prediction"] if summary_baseline_row is not None else "n/a"
    repeat2_answer = summary_repeat2_row["parsed_prediction"] if summary_repeat2_row is not None else "n/a"
    padding_answer = summary_padding_row["parsed_prediction"] if summary_padding_row is not None else "n/a"

    hook_intro_block = mo.callout(
        mo.md(
            "\n".join(
                [
                    f"**Question**: {question_text}",
                    f"**Gold answer**: `{gold_text}`",
                    "",
                    f"Baseline lands on `{baseline_answer}`. Repeating the full prompt fixes it with `{repeat2_answer}`. Padding still misses with `{padding_answer}`.",
                ]
            )
        ),
        kind="neutral",
    )
    return hook_intro_block


@app.cell
def __(hook_rows, mo, variant_labels):
    hook_baseline_row = hook_rows.get("baseline")
    hook_repeat2_row = hook_rows.get("repeat_full_2x")
    hook_padding_row = hook_rows.get("padding")

    def render_card(title: str, answer: str, status: str, tone: str, note: str) -> object:
        if tone == "success":
            border = "#22c55e"
            bg = "#f0fdf4"
            badge_bg = "#dcfce7"
            badge_fg = "#166534"
        else:
            border = "#ef4444"
            bg = "#fef2f2"
            badge_bg = "#fee2e2"
            badge_fg = "#991b1b"

        return mo.md(
            f"""
<div style="border: 2px solid {border}; border-radius: 16px; background: {bg}; padding: 20px; min-height: 280px; height: 100%; display: flex; flex-direction: column; justify-content: space-between;">
  <div style="font-size: 0.82rem; font-weight: 700; letter-spacing: 0.04em; text-transform: uppercase; color: #475569;">{title}</div>
  <div style="margin-top: 14px; font-size: 1.8rem; font-weight: 800; color: #0f172a;"><code>{answer}</code></div>
  <div style="margin-top: 12px; font-size: 0.98rem; color: #334155; flex: 1 1 auto;">{note}</div>
  <div style="margin-top: 18px;">
    <span style="display: inline-block; padding: 5px 10px; border-radius: 999px; background: {badge_bg}; color: {badge_fg}; font-size: 0.82rem; font-weight: 700;">{status}</span>
  </div>
</div>
"""
        )

    cards = []
    if hook_baseline_row is not None:
        cards.append(
            render_card(
                title=variant_labels["baseline"],
                answer=str(hook_baseline_row["parsed_prediction"]),
                status="Incorrect" if not bool(hook_baseline_row["correct"]) else "Correct",
                tone="warn" if not bool(hook_baseline_row["correct"]) else "success",
                note="Misses the position cue in this retrieval example.",
            )
        )
    if hook_repeat2_row is not None:
        cards.append(
            render_card(
                title=variant_labels["repeat_full_2x"],
                answer=str(hook_repeat2_row["parsed_prediction"]),
                status="Correct" if bool(hook_repeat2_row["correct"]) else "Incorrect",
                tone="success" if bool(hook_repeat2_row["correct"]) else "warn",
                note="Repeating the actual content is enough to recover the right item.",
            )
        )
    if hook_padding_row is not None:
        cards.append(
            render_card(
                title=variant_labels["padding"],
                answer=str(hook_padding_row["parsed_prediction"]),
                status="Incorrect" if not bool(hook_padding_row["correct"]) else "Correct",
                tone="warn" if not bool(hook_padding_row["correct"]) else "success",
                note="Longer input alone does not fix the mistake.",
            )
        )

    hook_visual_block = mo.hstack(cards, widths="equal", gap=0.4) if cards else mo.md("")
    return hook_visual_block


@app.cell
def __(mo):
    paper_snapshot = mo.callout(
        mo.md(
            """
            **Paper in 30 seconds**

            The paper [*Prompt Repetition Improves Non-Reasoning LLMs*](https://arxiv.org/html/2512.14982v1) proposes a simple transform: send `<QUERY><QUERY>` instead of `<QUERY>`. The authors argue that because causal LMs process prompts left-to-right, the second copy lets prompt tokens attend to the whole prompt more effectively. They evaluate 7 models across 7 benchmarks and report that, in the non-reasoning setting, prompt repetition wins 47 of 70 benchmark-model comparisons with 0 losses. They also emphasize that output format, output length, and latency usually stay similar.
            """
        ),
        kind="neutral",
    )
    return paper_snapshot


@app.cell
def __(mo):
    mechanism_block = mo.callout(
        mo.md(
            """
            **Why repetition might help**

            ```text
            baseline:   [context ... question] -> answer
            repeat 2x:  [context ... question][context ... question] -> answer
            padding:    [context ... question][.................] -> answer
            ```

            `repeat_full_2x` repeats the actual information. `padding` only increases prompt length. If repetition helps but padding does not, that is evidence that the gain comes from duplicated content rather than token count alone.
            """
        ),
        kind="neutral",
    )
    return mechanism_block


@app.cell
def __(mo):
    scope_block = mo.callout(
        mo.md(
            """
            **What this notebook reproduces vs extends**

            | Aspect | Paper | This notebook |
            | --- | --- | --- |
            | Models | 7 models from multiple providers | 1 model: `gpt-4o-mini` |
            | Benchmarks | 7 benchmarks, including ARC, OpenBookQA, GSM8K, MMLU-Pro, MATH, NameIndex, MiddleMatch | 45 curated tasks across retrieval, between-items, science MCQ, and critical-detail |
            | Core claim | Full prompt repetition helps in the non-reasoning setting | We test the same basic claim with a smaller offline setup |
            | Extensions | Variants and efficiency analysis | We compare `2x`, `4x`, `padding`, `question-only`, and a structured critical-fields variant |

            The point is not full reproduction. The point is to bring the paper’s core idea to life and make its tradeoffs inspectable. The `retrieval` and `between-items` slices are lightweight analogues to the paper’s custom `NameIndex` and `MiddleMatch` tasks, not replacements for the full original benchmarks.
            """
        ),
        kind="neutral",
    )
    return scope_block


@app.cell
def __(mo):
    replication_context_block = mo.md(
        """
        This section is the notebook's analogue to the paper's main result. In the non-reasoning setting, the paper reports that prompt repetition wins 47 of 70 model-benchmark comparisons and loses 0. It also uses `padding` as a control to show that the gain is not explained by prompt length alone.

        These plots test three ideas: whether full repetition helps, whether padding explains the gain, and whether repeating more than twice adds value in this notebook.
        """
    )
    return replication_context_block


@app.cell
def __(mo, run_config, run_name, summary_rows):
    if summary_rows:
        best_row = max(summary_rows, key=lambda row: float(row["accuracy"]))
        slice_summary_lookup = {str(row["variant"]): row for row in summary_rows}
        stat_cards = [
            mo.stat(
                value=f"{float(row['accuracy']) * 100:.1f}%",
                label=row["label"],
                caption=f"{row['correct_count']}/{row['total_count']} correct",
                bordered=True,
            )
            for row in summary_rows
        ]
        upper_cards = stat_cards[:3]
        lower_cards = stat_cards[3:]
        summary_rows_block = [mo.hstack(upper_cards, widths="equal", gap=0.35)]
        if lower_cards:
            summary_rows_block.append(mo.hstack(lower_cards, widths="equal", gap=0.35))
        summary_stats = mo.vstack(summary_rows_block, gap=0.35)
        run_note = mo.md(
            f"`run:` {run_name}   |   `provider:` {run_config['provider']}   |   `model:` {run_config['model']}   |   `generated:` {run_config['generated_at_utc']}"
        )
        best_repeat2_row = slice_summary_lookup.get("repeat_full_2x")
        best_repeat4_row = slice_summary_lookup.get("repeat_full_4x")
        if best_repeat2_row and best_repeat4_row and abs(float(best_repeat2_row["accuracy"]) - float(best_repeat4_row["accuracy"])) < 1e-9:
            takeaway = mo.callout(
                mo.md(
                    f"`Repeat full prompt 2x` and `Repeat full prompt 4x` tie on accuracy in this slice at `{float(best_repeat2_row['accuracy']) * 100:.1f}%`, but `2x` uses far fewer input tokens. That makes `2x` the better default."
                ),
                kind="success",
            )
        else:
            takeaway = mo.callout(
                mo.md(
                    f"The current slice is led by `{best_row['label']}` at `{float(best_row['accuracy']) * 100:.1f}%`."
                ),
                kind="success",
            )
    else:
        summary_stats = mo.md("No summary rows available.")
        run_note = mo.md("No run metadata available.")
        takeaway = mo.callout("No results found for the current slice.", kind="warn")
    return run_note, summary_stats, takeaway


@app.cell
def __(mo, summary_rows):
    control_summary_lookup = {str(row["variant"]): row for row in summary_rows}
    control_baseline_row = control_summary_lookup.get("baseline")
    control_repeat2_row = control_summary_lookup.get("repeat_full_2x")
    control_padding_row = control_summary_lookup.get("padding")

    if control_baseline_row and control_repeat2_row and control_padding_row:
        baseline_acc = float(control_baseline_row["accuracy"]) * 100
        repeat2_acc = float(control_repeat2_row["accuracy"]) * 100
        padding_acc = float(control_padding_row["accuracy"]) * 100
        if repeat2_acc > padding_acc and padding_acc <= baseline_acc + 0.5:
            control_note = mo.callout(
                mo.md(
                    f"**Control result.** Padding stays near baseline on this slice ({padding_acc:.1f}% vs {baseline_acc:.1f}%), while Repeat full prompt 2x rises to {repeat2_acc:.1f}%. That is the paper's control story in miniature: extra length alone is not enough."
                ),
                kind="success",
            )
        else:
            control_note = mo.callout(
                mo.md(
                    f"**Control result.** Padding reaches {padding_acc:.1f}%, baseline reaches {baseline_acc:.1f}%, and Repeat full prompt 2x reaches {repeat2_acc:.1f}%. This slice only partially supports the paper's padding control story, so it should be interpreted cautiously."
                ),
                kind="warn",
            )
    else:
        control_note = mo.callout("Padding results are not available for this slice.", kind="neutral")
    return control_note


@app.cell
def __(mo, summary_rows):
    replication_summary_lookup = {str(row["variant"]): row for row in summary_rows}
    replication_repeat2_row = replication_summary_lookup.get("repeat_full_2x")
    replication_repeat4_row = replication_summary_lookup.get("repeat_full_4x")
    replication_padding_row = replication_summary_lookup.get("padding")
    replication_baseline_row = replication_summary_lookup.get("baseline")

    if replication_repeat2_row and replication_repeat4_row and replication_padding_row and replication_baseline_row:
        replication_note = mo.callout(
            mo.md(
                f"**How to read this chart.** Repeat full prompt 2x and Repeat full prompt 4x both reach {float(replication_repeat2_row['accuracy']) * 100:.1f}% on this slice. The difference is cost: 4x uses far more input budget, while Padding control stays much closer to baseline at {float(replication_padding_row['accuracy']) * 100:.1f}%."
            ),
            kind="neutral",
        )
    else:
        replication_note = mo.md("")
    return replication_note


@app.cell
def __(mo, rows_by_sample, selected_family, selected_subtype, slice_examples):
    def sample_in_slice(sample_id: str) -> bool:
        if sample_id not in rows_by_sample:
            return False
        sample_family = str(rows_by_sample[sample_id]["baseline"]["task_family"])
        sample_subtype = rows_by_sample[sample_id]["baseline"]["detail_subtype"]
        if selected_family != "all" and sample_family != selected_family:
            return False
        if selected_subtype != "all" and selected_family in {"all", "critical-detail"}:
            return sample_subtype == selected_subtype
        return True

    helped = []
    repeat2_hurt = []
    question_only_hurt = []
    repeat4_hurt = []
    critical_fields_hurt = []
    critical_fields_helped = []

    for sample_case in slice_examples:
        case_id = str(sample_case["sample_id"])
        if not sample_in_slice(case_id):
            continue
        sample_rows = rows_by_sample[case_id]
        case_baseline_row = sample_rows["baseline"]
        sample_repeat2_row = sample_rows["repeat_full_2x"]
        sample_repeat4_row = sample_rows["repeat_full_4x"]
        question_row = sample_rows["repeat_question_only"]
        critical_row = sample_rows["critical_fields_then_answer"]

        if (not case_baseline_row["correct"]) and sample_repeat2_row["correct"]:
            helped.append(case_id)
        if case_baseline_row["correct"] and (not sample_repeat2_row["correct"]):
            repeat2_hurt.append(case_id)
        if case_baseline_row["correct"] and (not question_row["correct"]):
            question_only_hurt.append(case_id)
        if sample_repeat2_row["correct"] and (not sample_repeat4_row["correct"]):
            repeat4_hurt.append(case_id)
        if case_baseline_row["correct"] and (not critical_row["correct"]):
            critical_fields_hurt.append(case_id)
        if (not case_baseline_row["correct"]) and critical_row["correct"]:
            critical_fields_helped.append(case_id)

    def format_examples(items: list[str]) -> str:
        if not items:
            return "none"
        visible = ", ".join(items[:4])
        extra = len(items) - 4
        return f"{visible} (+{extra} more)" if extra > 0 else visible

    failure_lines = []
    if helped:
        failure_lines.append(f"- **Repeat full prompt 2x rescues**: {format_examples(helped)}")
    if repeat2_hurt:
        failure_lines.append(f"- **Repeat full prompt 2x regressions**: {format_examples(repeat2_hurt)}")
    if question_only_hurt:
        failure_lines.append(f"- **Repeat question only regressions**: {format_examples(question_only_hurt)}")
    if repeat4_hurt:
        failure_lines.append(f"- **Repeat full prompt 4x regressions**: {format_examples(repeat4_hurt)}")
    if critical_fields_hurt:
        failure_lines.append(f"- **Critical fields regressions**: {format_examples(critical_fields_hurt)}")
    if critical_fields_helped:
        failure_lines.append(f"- **Critical fields rescues**: {format_examples(critical_fields_helped)}")

    if not failure_lines:
        failure_lines.append("- No notable failure or rescue cases in this slice.")

    failure_block = mo.callout(
        mo.md(
            "Most informative cases in this slice:\n\n" + "\n".join(failure_lines)
        ),
        kind="neutral",
    )
    return failure_block


@app.cell
def __(mo):
    alignment_block = mo.callout(
        mo.md(
            """
            **How this notebook aligns with the paper**

            1. It supports the paper’s main direction: full prompt repetition is stronger than baseline on the tasks where order and position matter most.
            2. It supports the paper’s control logic: `padding` does not behave like true repetition.
            3. It also echoes one of the paper’s side observations: repeating only part of the prompt is not enough.

            **Where it differs**

            1. Our critical-detail slice saturated early, so it became more of a control than a source of gains.
            2. In this smaller setup, `repeat_full_2x` is strong but not flawless, so the right recommendation is “good default,” not “universal fix.”
            """
        ),
        kind="neutral",
    )
    return alignment_block


@app.cell
def __(mo):
    critical_context_block = mo.md(
        """
        The paper's custom tasks, `NameIndex` and `MiddleMatch`, were designed to make order and position effects obvious. Our `critical-detail` slice is a different extension: it asks whether repetition also helps when one small detail, such as a negation, date, number, unit, language, or entity, flips the answer.

        Treat this section as exploratory. It is motivated by the paper's custom-task setup, but it is not one of the paper's reported benchmarks.
        """
    )
    return critical_context_block


@app.cell
def __(mo, selected_family):
    if selected_family in {"all", "critical-detail"}:
        critical_note = mo.callout(
            mo.md(
                "The critical-detail track ended up acting more like a control slice than the main source of gains: in this run, baseline already solved it almost perfectly."
            ),
            kind="neutral",
        )
    else:
        critical_note = mo.md("")
    return critical_note


@app.cell
def __(accuracy_chart, alignment_block, behavior_cluster_cards, behavior_cluster_heatmap, behavior_context_block, behavior_map_note, comparison_table, control_note, critical_context_block, critical_note, detail_tabs, example_note, failure_block, heatmap_plot, hook_intro_block, hook_visual_block, inspect_control_stack, mechanism_block, mo, paper_snapshot, repeat2_flow_plot, replication_context_block, replication_note, run_note, scope_block, slice_control_row, slice_hint_text, summary_stats, takeaway, tiny_hint, tradeoff_plot):
    notebook = mo.vstack(
        [
            mo.md("# Prompt repetition can help, but only the right kind"),
            mo.md(
                """
                This notebook is a small, interactive reproduction of one paper claim: repeating the full prompt can improve non-reasoning performance without turning the response into a chain-of-thought style output.
                """
            ),
            paper_snapshot,
            mechanism_block,
            mo.md("## One example first"),
            hook_intro_block,
            hook_visual_block,
            scope_block,
            run_note,
            mo.md("## Then the full slice"),
            replication_context_block,
            mo.md("<a id='slice-controls'></a>"),
            slice_control_row,
            tiny_hint(slice_hint_text),
            summary_stats,
            tiny_hint(slice_hint_text),
            accuracy_chart,
            tiny_hint(slice_hint_text),
            tradeoff_plot,
            replication_note,
            control_note,
            mo.md("## Behavior map"),
            behavior_context_block,
            behavior_map_note,
            tiny_hint(slice_hint_text),
            repeat2_flow_plot,
            tiny_hint(slice_hint_text),
            behavior_cluster_heatmap,
            tiny_hint(slice_hint_text),
            behavior_cluster_cards,
            mo.md("## Inspect any example"),
            mo.md("Choose an outcome bucket and one concrete example from the current slice."),
            tiny_hint(slice_hint_text),
            inspect_control_stack,
            comparison_table,
            example_note,
            detail_tabs,
            mo.md("## Our extension: critical-detail slice"),
            critical_context_block,
            tiny_hint(slice_hint_text),
            heatmap_plot,
            critical_note,
            mo.md("## Failure modes"),
            tiny_hint(slice_hint_text),
            failure_block,
            mo.md("## What matches the paper, and what differs"),
            alignment_block,
            mo.md("## Practical takeaway"),
            takeaway,
            mo.callout(
                mo.md(
                    "Across the full run, `repeat_full_2x` is the best default. `padding` acts as the key control, `repeat_full_4x` adds cost and can regress, `repeat_question_only` is unreliable, and `critical_fields_then_answer` is interesting but not stronger than simple 2x repetition."
                ),
                kind="success",
            ),
        ],
        gap=0.75,
    )
    notebook
    return


if __name__ == "__main__":
    app.run()
