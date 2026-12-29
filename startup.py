# @KiraDevX
# @zox_z7
# @YO4RU

import asyncio

import api.token_thread
from account import load_account
from api.emote import equie_emote
from auth import GeNeRaTeAccEss, GetLoginData, InspectToken, MajorLogin, PingLogin, xAuThSTarTuP
from cfonts import render
from connections.chat import TcPChaT
from connections.online import TcPOnLine
from payload import DecRypTLoGinDaTa, DecRypTMajoRLoGin, EncRypTGetLoginData, EncRypTMajoRLoGin
from state import state
from music_player import VoicePlayer
from messaging import SEndMsG, SEndPacKeT

# @KiraDevX | @zox_z7 | @YO4RU
async def MaiiiinE():
    # @KiraDevX | @zox_z7 | @YO4RU
    account = load_account()
    if not account:
        return None
    Uid, Pw = account
    open_id, access_token = await GeNeRaTeAccEss(Uid, Pw)
    if not open_id or not access_token: print("Error - Could not get access token!"); return None
    platform_id = 2
    PyL = await EncRypTMajoRLoGin(open_id, access_token, platform_id)
    MajoRLoGinResPonsE = await MajorLogin(PyL)
    if not MajoRLoGinResPonsE:
        try:
            platform_id = await InspectToken(access_token)
        except:
            platform_id = 2
        PyL = await EncRypTMajoRLoGin(open_id, access_token, platform_id)
        MajoRLoGinResPonsE = await MajorLogin(PyL)
        if not MajoRLoGinResPonsE: print("Error - Account is banned or not created!"); return None
    MajoRLoGinauTh = await DecRypTMajoRLoGin(MajoRLoGinResPonsE)
    UrL = MajoRLoGinauTh.url
    print(UrL)
    state.region = MajoRLoGinauTh.region
    state.ToKen = MajoRLoGinauTh.token
    TarGeT = MajoRLoGinauTh.account_uid
    state.bot_uid = TarGeT
    key = MajoRLoGinauTh.key
    iv = MajoRLoGinauTh.iv
    timestamp = MajoRLoGinauTh.timestamp
    await PingLogin()
    PyL2 = await EncRypTGetLoginData(open_id, access_token, platform_id)
    LoGinDaTa = await GetLoginData(UrL, PyL2, state.ToKen)
    if not LoGinDaTa: print("Error - Could not get port from login data!"); return None
    LoGinDaTaUncRypTinG = await DecRypTLoGinDaTa(LoGinDaTa)
    state.login_data_raw = LoGinDaTa

    async def send_music_status(message):
        owner_id = state.team_owner_uid
        if owner_id is None or state.whisper_writer is None:
            return
        packet = await SEndMsG(0, message, int(owner_id), int(owner_id), key, iv)
        await SEndPacKeT(state.whisper_writer, state.online_writer, 'ChaT', packet)

    state.music_player = VoicePlayer(
        str(TarGeT),
        rEgIoNpReFiX=str(state.region or 'ME'),
        eXtReGiOn=str(state.region or 'ME').lower()[:2],
        sEnDcHaT=send_music_status,
    )
    state.music_player.CoNfIgUrE(LoGinDaTa, state.region)

    OnLinePorTs = LoGinDaTaUncRypTinG.Online_IP_Port
    ChaTPorTs = LoGinDaTaUncRypTinG.AccountIP_Port
    if ':' not in OnLinePorTs:
        OnLinePorTs = "0.0.0.0:0"
    if ':' not in ChaTPorTs:
        ChaTPorTs = "0.0.0.0:0"
    OnLineiP, OnLineporT = OnLinePorTs.split(":")
    ChaTiP, ChaTporT = ChaTPorTs.split(":")
    acc_name = LoGinDaTaUncRypTinG.AccountName
    print(f'Token received (length {len(state.ToKen)})')
    equie_emote(state.ToKen, UrL)
    AutHToKen = await xAuThSTarTuP(int(TarGeT), state.ToKen, int(timestamp), key, iv, chat=True)
    OnLineAutHToKen = await xAuThSTarTuP(int(TarGeT), state.ToKen, int(timestamp), key, iv)
    ready_event = asyncio.Event()
    task1 = asyncio.create_task(TcPChaT(ChaTiP, ChaTporT, AutHToKen, key, iv, LoGinDaTaUncRypTinG, ready_event, state.region))
    await ready_event.wait()
    await asyncio.sleep(1)
    task2 = asyncio.create_task(TcPOnLine(OnLineiP, OnLineporT, key, iv, OnLineAutHToKen))
    print(render('TCP', colors=['white', 'green'], align='center'))
    print('')
    print(f" - Region => {state.region}".format(state.region))
    print(f" - Bot is online, bot id: {TarGeT} | Bot name: {acc_name}\n")
    print(f" - Bot by | Kira TCP ! (:")
    await asyncio.gather(task1, task2)

# @KiraDevX | @zox_z7 | @YO4RU
async def StarTinG():
    # @KiraDevX | @zox_z7 | @YO4RU
    while True:
        try: await asyncio.wait_for(MaiiiinE(), timeout=7 * 60 * 60)
        except asyncio.TimeoutError: print("Token expired! Restarting...")
        except Exception as e: print(f"Error - {e} => Restarting..."); await asyncio.sleep(5)

# @KiraDevX | @zox_z7 | @YO4RU
