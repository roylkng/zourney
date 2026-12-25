# -*- coding: utf-8 -*-
import json, pathlib
REFR=[["evayāmarut","evayāmarut(?), 'evāya āmarut'; a refrain unit closing every verse of this hymn; formation uncertain","thus O Marut (refrain, unresolved)",["evayāmarut as 'evāya Āmarut, thus to Āmarut'"]]]
def rf():
    return [list(x) for x in REFR]
V={}
V["07"]=dict(
 translation="These, the-Rudra-like, the-well-sacrificing, to-the-fire; as, the-mighty-glorying, let-they-protect; 'thus O Marut'; the-long, the-broad, he-trode; the-abode, the-earthly; of-whom, in-the-aims, forth, the-greatness; the-boonings thus, of-the-wonderful-deeds.",
 notes="The Rudra-like, the well-sacrificing; the greatness in the aims.",
 open_questions="Six source artifacts occur in this verse: the INTERNAL-SPACE unit śardhāṃs i, which holds a word and a bare i run together; the compound tuvi-dyumnāḥ; the compound adbhuta-enasām; the unit paprathe; the unit pārthivam; and the unit sadma. The reading of śardhāṃs i as 'the boonings thus' is provisional and the internal space is NOT resolved. The compound adbhuta-enasām recurs from RV 5.69.2 in a related form.",
 words=[
  ["te","tad; nominative pl. m.","these",[]],
  ["rudrāsaḥ","rudrāsaḥ(?), 'the Rudra-like'; formation uncertain","the Rudra-like (uncertain)",["rudrāsaḥ as 'of the Rudras, the Rudra-warders'"]],
  ["su-makhāḥ","su + makhāḥ, 'the well-sacrificing'; compound, sense uncertain","the well-sacrificing",["su-makhāḥ written without the compound hyphen"]],
  ["agnayaḥ","agni; recurs from RV 5.87.3 and RV 5.87.6","to the fire",[]],
  ["yathā","yathā, indeclinable, 'as'","as",[]],
  ["tuvi-dyumnāḥ","tuvi + dyumnāḥ, 'the mighty-glorying'; compound, sense uncertain","the mighty-glorying (uncertain)",["tuvi-dyumnāḥ written without the compound hyphen"]],
  ["avantu","√vṛ(?), 'let them protect'; imperative 3rd pl.","let them protect!",[]],
 ]+rf()+[
  ["dīrgham","dīrgham(?), 'the long'; formation uncertain","the long",[]],
  ["pṛthu","pṛthu(?), 'the broad'; formation uncertain","the broad",[]],
  ["paprathe","√prath(?), 'he trode'; formation uncertain","he trode (uncertain)",["paprathe as 'he spread, he trode'"]],
  ["sadma","sadma(?), 'the abode'; formation uncertain","the abode",["sadma as 'the abode, the dwelling'"]],
  ["pārthivam","pārthivam(?), 'the earthly'; recurs from RV 5.81.3 in the form pārthivāni","the earthly (uncertain)",["pārthivam as 'of the earth, the earthly'"]],
  ["yeṣām","yam, relative pronoun; genitive pl.","of whom",[]],
  ["ajmeṣu","ajmi(?), 'in the aims'; locative pl.","in the aims",[]],
  ["ā","ā, prefix","forth",[]],
  ["mahaḥ","mahaḥ(?), 'the greatness'; recurs from RV 5.87.8","the greatness",["mahaḥ as 'the great, the mighty'"]],
  ["śardhāṃs i","śardhāṃs with an internal space before i; retained verbatim","the boonings thus (source form unresolved)",["śardhāṃs and i read in order",
    "the expected pada units would be two, not one",
    "the same internal-space pattern occurs at ucyas i (RV 5.81.4), p itā (RV 5.83.6) and akar ity akaḥ (RV 5.80.6)"]],
  ["adbhuta-enasām","adbhuta + enasām, 'of the wonderful deeds'; compound, sense uncertain","of the wonderful deeds (uncertain)",["adbhuta-enasām written without the compound hyphen"]],
 ])
V["08"]=dict(
 translation="The-not-hating, us, O-Maruts, to-go, forth, be-inclining; he-hears, the-invocation, the-praiser; 'thus O Marut'; of-Viṣṇu, the-greatness, the-well-joined, he-stretched-forth; at-him, the-chariot-seeking; not, the-taming; away, the-hatreds, you-two-protect thus.",
 notes="The not-hating Maruts hear; of Viṣṇu's greatness, he stretched.",
 open_questions="Six source artifacts occur in this verse: the ATTACHED GLOSS sanutariti, which holds a word and an iti gloss run together; the compound sa-manyavaḥ; the unit adveṣaḥ; the unit itana; the unit yuyotana; and the unit daṃsanā. The unit mahaḥ recurs from RV 5.87.7. The unit apa recurs from RV 5.84.3. The reading of adveṣaḥ as 'the not-hating' is provisional.",
 words=[
  ["adveṣaḥ","adveṣa(?), 'the not-hating'; negative formation, sense uncertain","the not-hating (uncertain)",["adveṣaḥ as 'the not-hating, the free of hate'"]],
  ["naḥ","asmad; dative or accusative pl.","us",[]],
  ["marutaḥ","Marut; recurs from RV 5.87.2","O Maruts",[]],
  ["gātum","gātum(?), 'to go'; infinitive formation, sense uncertain","to go (uncertain)",["gātum as 'to go, to come'"]],
  ["ā","ā, prefix","forth",[]],
  ["itana","itana(?), 'be inclining'; formation uncertain","be inclining (uncertain)",["itana as 'bend toward, be inclined'"]],
  ["śrota","√śru, 'he hears'; imperative or 3rd sg.","he hears",[]],
  ["havam","hava, 'the invocation'; recurs from RV 5.75.1 through .9, .77.2 and RV 5.78.5","the invocation",[]],
  ["jarituḥ","jarituḥ(?), 'the praiser'; formation uncertain","the praiser",["jarituḥ as 'the praising, the caller'"]],
 ]+rf()+[
  ["viṣṇoḥ","Viṣṇu, 'of Viṣṇu'; genitive sg.","of Viṣṇu",[]],
  ["mahaḥ","mahaḥ; recurs from RV 5.87.7","the greatness",["mahaḥ as 'the great, the mighty'"]],
  ["sa-manyavaḥ","sa + manyavaḥ, 'the well-joined'; compound, sense uncertain","the well-joined (uncertain)",["sa-manyavaḥ written without the compound hyphen"]],
  ["yuyotana","yuyotana(?), 'he stretched forth'; formation uncertain","he stretched forth (uncertain)",["yuyotana as 'he stretched, he extended'"]],
  ["smat","smat(?), 'at him'; formation uncertain","at him (uncertain)",["smat as 'from him, at him'"]],
  ["rathyaḥ","rathyaḥ(?), 'the chariot-seeking'; formation uncertain","the chariot-seeking (uncertain)",["rathyaḥ as 'for the chariot, the chariot-bound'"]],
  ["na","negative particle","not",[]],
  ["daṃsanā","daṃsanā(?), 'the taming'; formation uncertain","the taming",["daṃsanā as 'the taming, the subduing'"]],
  ["apa","apa, prefix","away",[]],
  ["dveṣāṃsi","dveṣa(?), 'the hatreds'; formation uncertain","the hatreds",["dveṣāṃsi as 'the hates, the enmities'"]],
  ["sanutariti","sanuta with an attached iti gloss run together; retained verbatim","you two protect thus (attached gloss retained)",["sanuta and iti taken apart"]],
 ])
V["09"]=dict(
 translation="Go, us, the-sacrifice, the-sacrifice-worthy, the-well-peace; he-hears, the-invocation, the-protector; 'thus O Marut'; the-elder, not, to-the-mountains, the-not-mindful; you-two, of-him, the-ahead-thinking, may-they-be; the-hard-to-be-born, the-resting.",
 notes="Go to the sacrifice; the elder, the ahead-thinking.",
 open_questions="Six source artifacts occur in this verse: the compound su-śami; the compound vi-omani; the compound pra-cetasaḥ; the compound duḥ-dhartavaḥ; the unit jyeṣṭhāsaḥ; and the unit yajñiyāḥ. The unit evayāmarut recurs from RV 5.87.1 and closes the ninth and last verse of the hymn and of Mandala 5. The unit nidaḥ recurs from RV 5.87.6. The reading of vi-omani as 'the not-mindful' is provisional.",
 words=[
  ["ganta","√yā / ∩gan, 'go'; imperative 2nd pl.","go!",[]],
  ["naḥ","asmad; dative or accusative pl.","us",[]],
  ["yajñam","yajña, 'the sacrifice'; recurs from RV 5.41.2, .73.9, .77.1, .78.3 and RV 5.82.3","the sacrifice",[]],
  ["yajñiyāḥ","yajñīya(?), 'the sacrifice-worthy'; formation uncertain","the sacrifice-worthy (uncertain)",["yajñiyāḥ as 'of the sacrifice, the sacrificial'"]],
  ["su-śami","su + śami, 'the well-peace'; compound, sense uncertain","the well-peace (uncertain)",["su-śami written without the compound hyphen"]],
  ["śrota","√śru; recurs from RV 5.87.8","he hears",[]],
  ["havam","hava; recurs from RV 5.87.8","the invocation",[]],
  ["arakṣaḥ","arakṣaḥ(?), 'the protector'; formation uncertain","the protector",["arakṣaḥ as 'the protector, the guardian'"]],
 ]+rf()+[
  ["jyeṣṭhāsaḥ","jyeṣṭhāsaḥ(?), 'the elder'; formation uncertain","the elder",["jyeṣṭhāsaḥ as 'the elder, the eldest'"]],
  ["na","negative particle","not",[]],
  ["parvatāsaḥ","parvata; recurs from RV 5.86.4","to the mountains",[]],
  ["vi-omani","vi + omani, 'the not-mindful'; negative formation, sense uncertain","the not-mindful (uncertain)",["vi-omani written without the compound hyphen"]],
  ["yūyam","yuṣmad; nominative pl.","you two",[]],
  ["tasya","tad; genitive sg.","of him",[]],
  ["pra-cetasaḥ","pra + cetasaḥ, 'the ahead-thinking'; compound, sense uncertain","the ahead-thinking (uncertain)",["pra-cetasaḥ written without the compound hyphen"]],
  ["syāta","√as / ∩s, 'may they be'; optative 3rd pl.","may they be!",[]],
  ["duḥ-dhartavaḥ","duḥ + dhartavaḥ, 'the hard-to-be-born'; compound, sense uncertain","the hard-to-be-born (uncertain)",["duḥ-dhartavaḥ written without the compound hyphen"]],
  ["nidaḥ","nidaḥ; recurs from RV 5.87.6","the resting",["nidaḥ as 'the resting, the sleep'"]],
 ])
pathlib.Path('work/parts/087c.json').write_text(json.dumps(V,ensure_ascii=False,indent=1)+"\n",encoding='utf-8')
print('087c:',sorted(V),'units:',sum(len(v['words']) for v in V.values()))
