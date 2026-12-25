# -*- coding: utf-8 -*-
import json, pathlib
REFR=[["evayāmarut","evayāmarut(?), 'evāya āmarut'; a refrain unit closing every verse of this hymn; formation uncertain","thus O Marut (refrain, unresolved)",["evayāmarut as 'evāya Āmarut, thus to Āmarut'"]]]
def rf():
    return [list(x) for x in REFR]
V={}
V["01"]=dict(
 translation="Forth, your, for-me, the-thoughts, let-they-come, to-Viṣṇu, to-the-Marut-warder; the-mountain-born; 'thus O Marut'; forth, for-trusting, forth-to-be-sacrificed, to-the-well-digging, to-you; to-the-boon-wishing, to-the-oath-swift, to-the-strength.",
 notes="The thoughts come to Viṣṇu; the Marut-warder; thus O Marut.",
 open_questions="Five source artifacts occur in this verse: the compound giri-jāḥ; the compound pra-yajyave; the compound su-khādaye; the compound bhandat-iṣṭaye; and the compound dhuni-vratāya. The refrain unit evayāmarut closes every verse of this hymn. The reading of evayāmarut itself is NOT resolved; it stands as the source holds it.",
 words=[
  ["pra","pra, prefix","forth",[]],
  ["vaḥ","yuṣmad; genitive sg.","your",[]],
  ["mahe","asmad; dative sg.","for me",[]],
  ["matayaḥ","matayaḥ(?), 'the thoughts'; formation uncertain","the thoughts",["matayaḥ as 'the thoughts, the intents'"]],
  ["yantu","√yā, 'let them come'; imperative 3rd pl.","let them come!",[]],
  ["viṣṇave","Viṣṇu, 'to Viṣṇu'; dative sg.","to Viṣṇu",[]],
  ["marutvate","marutvata(?), 'to the Marut-warder'; formation uncertain","to the Marut-warder (uncertain)",["marutvate as 'to the Marut-warder, to the Marut-protector'"]],
  ["giri-jāḥ","giri + jāḥ, 'the mountain-born'; compound, sense uncertain","the mountain-born (uncertain)",["giri-jāḥ written without the compound hyphen"]],
 ]+rf()+[
  ["pra","pra, prefix","forth",[]],
  ["śardhāya","śardhāya(?), 'for trusting'; dative formation, sense uncertain","for trusting (uncertain)",["śardhāya as 'for trust, for faith'"]],
  ["pra-yajyave","pra + yajyave, 'forth to be sacrificed'; compound, sense uncertain","forth to be sacrificed (uncertain)",["pra-yajyave written without the compound hyphen"]],
  ["su-khādaye","su + khādaye, 'to the well-digging'; compound, sense uncertain","to the well-digging (uncertain)",["su-khādaye written without the compound hyphen"]],
  ["tavase","yuṣmad; dative sg.","to you",[]],
  ["bhandat-iṣṭaye","bhandat + iṣṭaye, 'to the boon-wishing'; compound, sense uncertain","to the boon-wishing (uncertain)",["bhandat-iṣṭaye written without the compound hyphen"]],
  ["dhuni-vratāya","dhuni + vratāya, 'to the oath-swift'; compound, sense uncertain","to the oath-swift (uncertain)",["dhuni-vratāya written without the compound hyphen"]],
  ["śavase","śavase(?), 'to the strength'; dative formation, sense uncertain","to the strength (uncertain)",["śavase as 'for the strength, to the might'"]],
 ])
V["02"]=dict(
 translation="Forth, they-who, the-born, with-the-great; they-who, and, now, themselves, forth, with-the-knowing, they-say; 'thus O Marut'; the-offering, that, you-two, O-Maruts, not, he-dared-not; the-power, the-gifts, with-the-noise; that, of-these, the-not-dared, not, the-unrecked.",
 notes="The born with the great; the Maruts; not dared, not the unrecked.",
 open_questions="Six source artifacts occur in this verse: the unit ādhṛṣe; the unit adhṛṣṭāsaḥ; the unit adrayaḥ; the unit śavaḥ; the unit mahnā; and the unit dānā. The unit evayāmarut recurs from RV 5.87.1. The unit ca occurs twice. The reading of adhṛṣṭāsaḥ as 'the not-dared' is provisional.",
 words=[
  ["pra","pra, prefix","forth",[]],
  ["ye","mad / yuṣmad; nominative pl.","they who",[]],
  ["jātāḥ","jāta(?), 'the born'; participial formation","the born",[]],
  ["mahinā","mahinā(?), 'with the great'; instrumental formation, sense uncertain","with the great (uncertain)",["mahinā as 'by the mighty, with the great'"]],
  ["ye","mad / yuṣmad; repeated","they who",[]],
  ["ca","enclitic particle","and",[]],
  ["nu","enclitic particle","now",[]],
  ["svayam","svayam, indeclinable, 'themselves'","themselves",[]],
  ["pra","pra, prefix","forth",[]],
  ["vidmanā","vidmanā(?), 'with the knowing'; instrumental formation, sense uncertain","with the knowing (uncertain)",["vidmanā as 'by the knowing, with the wise'"]],
  ["bruvate","√vṛ / ∩vac(?), 'they say'; formation uncertain","they say (uncertain)",["bruvate as 'they say, they speak'"]],
 ]+rf()+[
  ["kratvā","kratvā(?), 'the offering'; formation uncertain","the offering",["kratvā as 'by the sacrifice, the offering'"]],
  ["tat","tat, 'that'; pronoun","that",[]],
  ["vaḥ","yuṣmad; genitive sg.","you two",[]],
  ["marutaḥ","Marut, 'O Maruts'; vocative pl.","O Maruts",[]],
  ["na","negative particle","not",[]],
  ["ādhṛṣe","ādhṛṣe(?), 'he dared not'; formation uncertain","he dared not (uncertain)",["ādhṛṣe as 'he did not dare, he presume not'"]],
  ["śavaḥ","śavaḥ; recurs from RV 5.86.3","the power",["śavaḥ as 'the powers, the strength'"]],
  ["dānā","dānā(?), 'the gifts'; formation uncertain","the gifts",["dānā as 'the gifts, the giving'"]],
  ["mahnā","mahnā(?), 'with the noise'; recurs from RV 5.84.1","with the noise (uncertain)",["mahnā as 'with the mighty, with the great'"]],
  ["tat","tat; pronoun; repeated","that",[]],
  ["eṣām","idam / asmad; genitive pl.","of these",[]],
  ["adhṛṣṭāsaḥ","adhṛṣṭāsaḥ(?), 'the not-dared'; negative formation, sense uncertain","the not-dared (uncertain)",["adhṛṣṭāsaḥ as 'the not-presuming, the un-daring'"]],
  ["na","negative particle","not",[]],
  ["adrayaḥ","adrayaḥ(?), 'the unrecked'; formation uncertain","the unrecked (uncertain)",["adrayaḥ as 'the not-smooth, the unrecked'"]],
 ])
V["03"]=dict(
 translation="Forth, they-who, of-heaven, of-the-great, they-heard; with-speech, the-well-praising, the-well-calling; 'thus O Marut'; not, of-whom, the-enmity, in-the-well-placed; the-sacrifice, forth, to-the-fire; not, the-self-lightning; forth, they-quake, of-the-shakings.",
 notes="They heard from heaven; the well-praising, the well-calling.",
 open_questions="Six source artifacts occur in this verse: the compound su-śukvānaḥ; the compound su-bhvaḥ; the compound sadha-sthe; the compound sva-vidyutaḥ; the unit spandrāsaḥ; and the unit dhunīnām. The unit evayāmarut recurs from RV 5.87.1. The unit irī is 'the enmity'. The reading of dhunīnām as 'of the shakings' is provisional.",
 words=[
  ["pra","pra, prefix","forth",[]],
  ["ye","mad / yuṣmad; nominative pl.","they who",[]],
  ["divaḥ","divaḥ(?), 'of heaven'; recurs from RV 5.74.1 through RV 5.84.3","of heaven",["divaḥ as 'the sky, the day'"]],
  ["bṛhataḥ","bṛhataḥ; recurs from RV 5.43.11, .59.7, .74.4, .76.4, .81.1 and RV 5.85.1","of the great",["bṛhataḥ as 'from the mighty'"]],
  ["śṛṇvire","√śru, 'they heard'; aorist 3rd pl.","they heard",[]],
  ["girā","girā(?), 'with speech'; instrumental formation","with speech",[]],
  ["su-śukvānaḥ","su + śukvānaḥ, 'the well-praising'; compound, sense uncertain","the well-praising (uncertain)",["su-śukvānaḥ written without the compound hyphen"]],
  ["su-bhvaḥ","su + bhvaḥ, 'the well-calling'; compound, sense uncertain","the well-calling (uncertain)",["su-bhvaḥ written without the compound hyphen"]],
 ]+rf()+[
  ["na","negative particle","not",[]],
  ["yeṣām","yam, relative pronoun; genitive pl.","of whom",[]],
  ["irī","irī(?), 'the enmity'; formation uncertain","the enmity",["irī as 'the enmity, the anger'"]],
  ["sadha-sthe","sadha + sthe, 'in the well-placed'; compound, sense uncertain","in the well-placed (uncertain)",["sadha-sthe written without the compound hyphen"]],
  ["īṣṭe","īṣṭi(?), 'the sacrifice'; formation uncertain","the sacrifice",[]],
  ["ā","ā, prefix","forth",[]],
  ["agnayaḥ","agni, 'to the fire'; dative sg.","to the fire",[]],
  ["na","negative particle","not",[]],
  ["sva-vidyutaḥ","sva + vidyutaḥ, 'the self-lightning'; compound, sense uncertain","the self-lightning (uncertain)",["sva-vidyutaḥ written without the compound hyphen"]],
  ["pra","pra, prefix","forth",[]],
  ["spandrāsaḥ","spandrāsaḥ(?), 'they quake'; formation uncertain","they quake (uncertain)",["spandrāsaḥ as 'they quake, they tremble'"]],
  ["dhunīnām","dhunīnām(?), 'of the shakings'; formation uncertain","of the shakings (uncertain)",["dhunīnām as 'of the shaking, of the pressing'"]],
 ])
pathlib.Path('work/parts/087a.json').write_text(json.dumps(V,ensure_ascii=False,indent=1)+"\n",encoding='utf-8')
print('087a:',sorted(V),'units:',sum(len(v['words']) for v in V.values()))
