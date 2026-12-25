# -*- coding: utf-8 -*-
import json, pathlib
REFR=[["evayāmarut","evayāmarut(?), 'evāya āmarut'; a refrain unit closing every verse of this hymn; formation uncertain","thus O Marut (refrain, unresolved)",["evayāmarut as 'evāya Āmarut, thus to Āmarut'"]]]
def rf():
    return [list(x) for x in REFR]
V={}
V["04"]=dict(
 translation="He, he-strode, of-the-great; out, the-wide-striding; from-the-equal-mind, from-the-assembly; 'thus O Marut'; when, not-yoked, by-himself, of-himself, upon, with-the-shinings; the-not-quaking, the-not-greatening, he-goes-beyond; the-elder-grown, with-men.",
 notes="He strode wide; the not-quaking, the elder-grown.",
 open_questions="Six source artifacts occur in this verse: the DOUBLED-HYPHEN unit śe--vṛdhaḥ; the compound uru-kṛamaḥ; the compound snu-bhiḥ; the compound vi-spardhasaḥ; the compound vi-mahasaḥ; and the compound nṛ-bhiḥ. The unit śe--vṛdhaḥ belongs to the doubled-hyphen family go--dāḥ, go--mat, pade--pade, rathe--śubham, go--matīḥ, go--iṣṭiṣu, jane--jane, go--pīthe recorded across Mandala 5. The reading of śe--vṛdhaḥ as 'the elder-grown' is provisional.",
 words=[
  ["saḥ","sa, pronoun; nominative sg. m.","he",[]],
  ["cakrame","√kram, 'he strode'; aorist 3rd sg.","he strode",[]],
  ["mahataḥ","mahat, 'of the great'; ablative or genitive sg.","of the great",[]],
  ["niḥ","niḥ, prefix","out",[]],
  ["uru-kṛamaḥ","uru + kṛamaḥ, 'the wide-striding'; compound, sense uncertain","the wide-striding (uncertain)",["uru-kṛamaḥ written without the compound hyphen"]],
  ["samānasmāt","samānasmāt(?), 'from the equal mind'; formation uncertain","from the equal mind (uncertain)",["samānasmāt as 'from the equal-breathed'"]],
  ["sadasaḥ","sadasaḥ(?), 'from the assembly'; formation uncertain","from the assembly (uncertain)",["sadasaḥ as 'from the assembly, from the house'"]],
 ]+rf()+[
  ["yadā","yadā, indeclinable, 'when'","when",[]],
  ["ayukta","a-yukta(?), 'not yoked'; negative formation, sense uncertain","not yoked (uncertain)",["ayukta as 'the not-yoked, the unyoked'"]],
  ["tmanā","tmanā(?), 'by himself'; instrumental formation","by himself",[]],
  ["svāt","svāt(?), 'of himself'; formation uncertain","of himself",[]],
  ["adhi","adhi, preposition","upon",[]],
  ["snu-bhiḥ","snu + bhiḥ, 'with the shinings'; compound, sense uncertain","with the shinings (uncertain)",["snu-bhiḥ written without the compound hyphen"]],
  ["vi-spardhasaḥ","vi + spardhasaḥ, 'the not-quaking'; negative formation, sense uncertain","the not-quaking (uncertain)",["vi-spardhasaḥ written without the compound hyphen"]],
  ["vi-mahasaḥ","vi + mahasaḥ, 'the not-greatening'; negative formation, sense uncertain","the not-greatening (uncertain)",["vi-mahasaḥ written without the compound hyphen"]],
  ["jigāti","√jī / ∩gā, 'he goes beyond'; formation uncertain","he goes beyond (uncertain)",["jigāti as 'he surpasses, he goes beyond'"]],
  ["śe--vṛdhaḥ","śe--vṛdhaḥ(?), 'the elder-grown'; doubled hyphen in the source","the elder-grown (uncertain)",["śe--vṛdhaḥ written with a single hyphen",
    "the doubled-hyphen family includes go--dāḥ, go--mat, pade--pade, rathe--śubham, go--matīḥ, go--iṣṭiṣu, jane--jane, go--pīthe"]],
  ["nṛ-bhiḥ","nṛ + bhiḥ, 'with men'; compound, sense uncertain","with men (uncertain)",["nṛ-bhiḥ written without the compound hyphen"]],
 ])
V["05"]=dict(
 translation="The-sound, not, you-two, like-the-blindness, he-shook; the-bull, the-wishing; he-wished, the-strong; 'thus O Marut'; by-which, the-strong, they-strive; the-self-shining, the-standing-lightning, the-golden, the-well-armed, the-arrow-having.",
 notes="The sound shook; the self-shining, the golden, the well-armed.",
 open_questions="Six source artifacts occur in this verse: the compound ama-vān; the compound sva-rociṣaḥ; the compound sthāḥ-raśmānaḥ; the compound su-āyudhāsaḥ; the unit rejayat; and the unit tveṣaḥ. The unit yayiḥ is 'he wished'. The reading of sthāḥ-raśmānaḥ as 'the standing-lightning' is provisional.",
 words=[
  ["svanaḥ","svanaḥ(?), 'the sound'; formation uncertain","the sound",[]],
  ["na","negative particle","not",[]],
  ["vaḥ","yuṣmad; genitive sg.","you two",[]],
  ["ama-vān","ama + vān, 'like the blindness'; compound, sense uncertain","like the blindness (uncertain)",["ama-vān written without the compound hyphen"]],
  ["rejayat","√rej(?), 'he shook'; formation uncertain","he shook",[]],
  ["vṛṣā","vṛṣā(?), 'the bull'; formation uncertain","the bull",["vṛṣā as 'the bull, the rain-giving'"]],
  ["tveṣaḥ","tveṣaḥ(?), 'the wishing'; formation uncertain","the wishing",["tveṣaḥ as 'the wishing, the desire'"]],
  ["yayiḥ","√yā / ∩vas(?), 'he wished'; formation uncertain","he wished (uncertain)",["yayiḥ as 'he wished, he desired'"]],
  ["taviṣaḥ","taviṣaḥ(?), 'the strong'; formation uncertain","the strong",["taviṣaḥ as 'the strong, the mighty'"]],
 ]+rf()+[
  ["yena","yam, relative pronoun; instrumental sg.","by which",[]],
  ["sahantaḥ","sahantaḥ(?), 'the strong, they strive'; formation uncertain","the strong, they strive (uncertain)",["sahantaḥ as 'the mighty, the enduring'"]],
  ["ṛñjata","ṛñjata(?), 'they strive'; formation uncertain","they strive (uncertain)",["ṛñjata as 'they strive, they contend'"]],
  ["sva-rociṣaḥ","sva + rociṣaḥ, 'the self-shining'; compound, sense uncertain","the self-shining (uncertain)",["sva-rociṣaḥ written without the compound hyphen"]],
  ["sthāḥ-raśmānaḥ","sthāḥ + raśmānaḥ, 'the standing-lightning'; compound, sense uncertain","the standing-lightning (uncertain)",["sthāḥ-raśmānaḥ written without the compound hyphen"]],
  ["hiraṇyayāḥ","hiraṇyayāḥ(?), 'the golden'; formation uncertain","the golden",[]],
  ["su-āyudhāsaḥ","su + āyudhāsaḥ, 'the well-armed'; compound, sense uncertain","the well-armed (uncertain)",["su-āyudhāsaḥ written without the compound hyphen"]],
  ["iṣmiṇaḥ","iṣmiṇaḥ(?), 'the arrow-having'; formation uncertain","the arrow-having (uncertain)",["iṣmiṇaḥ as 'of the arrow, the shaft-having'"]],
 ])
V["06"]=dict(
 translation="The-boundless, your, the-mightiness, the-grown-in-strength; the-wishing, the-power, let-it-come; 'thus O Marut'; the-standing-forth, indeed, in-the-slumber, the-co-seer; the-place, yours, us, it-grew-great; the-resting, the-desiring, not, to-the-fire.",
 notes="The boundless mightiness; the standing-forth in the slumber.",
 open_questions="Six source artifacts occur in this verse: the compound vṛddha-śavasaḥ; the compound pra-sitau; the compound sam-dṛśi, which recurs from RV 5.81.2 in the form sam-dṛśi; and the units sthātāraḥ, nidaḥ and śuśukvāṃsaḥ. The unit evayāmarut recurs from RV 5.87.1. The unit mahimā is 'the mightiness'. The reading of sam-dṛśi here as 'the co-seer' is provisional and the compound recurs from RV 5.81.2.",
 words=[
  ["apāraḥ","apāraḥ(?), 'the boundless'; negative formation, sense uncertain","the boundless (uncertain)",["apāraḥ as 'the boundless, the infinite'"]],
  ["vaḥ","yuṣmad; genitive sg.","your",[]],
  ["mahimā","mahimā(?), 'the mightiness'; formation uncertain","the mightiness",[]],
  ["vṛddha-śavasaḥ","vṛddha + śavasaḥ, 'the grown-in-strength'; compound, sense uncertain","the grown-in-strength (uncertain)",["vṛddha-śavasaḥ written without the compound hyphen"]],
  ["tveṣam","tveṣam(?), 'the wishing'; recurs from RV 5.87.5 in a related form","the wishing (uncertain)",["tveṣam as 'the wishing, the desire'"]],
  ["śavaḥ","śavaḥ; recurs from RV 5.86.3 and RV 5.87.2","the power",["śavaḥ as 'the powers, the strength'"]],
  ["avatu","√vi / ∩vas, 'let it come'; imperative 3rd sg.","let it come!",[]],
 ]+rf()+[
  ["sthātāraḥ","sthātāraḥ(?), 'the standing-forth'; formation uncertain","the standing-forth (uncertain)",["sthātāraḥ as 'the standing, the arising'"]],
  ["hi","enclitic particle","indeed",[]],
  ["pra-sitau","pra + sitau, 'in the slumber'; compound, sense uncertain","in the slumber (uncertain)",["pra-sitau written without the compound hyphen"]],
  ["sam-dṛśi","sam + dṛśi; recurs from RV 5.81.2","the co-seer (uncertain)",["sam-dṛśi written without the compound hyphen"]],
  ["sthana","sthana(?), 'the place'; formation uncertain","the place",[]],
  ["te","yuṣmad / tad; genitive or nominative","yours",[]],
  ["naḥ","asmad; dative or accusative pl.","us",[]],
  ["uruṣyata","√vṛh(?), 'it grew great'; formation uncertain","it grew great (uncertain)",["uruṣyata as 'it grew, it became great'"]],
  ["nidaḥ","nidaḥ(?), 'the resting'; formation uncertain","the resting",["nidaḥ as 'the resting, the sleep'"]],
  ["śuśukvāṃsaḥ","śuśukvāṃsaḥ(?), 'the desiring'; formation uncertain","the desiring (uncertain)",["śuśukvāṃsaḥ as 'the desirous, the wishing'"]],
  ["na","negative particle","not",[]],
  ["agnayaḥ","agni; recurs from RV 5.87.3","to the fire",[]],
 ])
pathlib.Path('work/parts/087b.json').write_text(json.dumps(V,ensure_ascii=False,indent=1)+"\n",encoding='utf-8')
print('087b:',sorted(V),'units:',sum(len(v['words']) for v in V.values()))
