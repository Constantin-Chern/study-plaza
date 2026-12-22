# Research watch: Bridge RNA / bridge recombinases and related programmable large-DNA editing.
# 2026-12-22: two new related papers (Bxb1 arm exchange in fission yeast, PNAS; PASSIGE/CAR-T review, Immunotherapy) + one IS110 context preprint not shown before.
RESEARCH = {
 "topic_zh": "Bridge RNA 与可编程大片段基因组编辑",
 "topic_en": "Bridge RNA and programmable large-DNA genome editing",
 "note": {
  "zh": "过去约7天（12月15–22日）没有找到新的 Bridge RNA / IS110 桥重组酶研究论文或预印本（12月16日的IS110预印本已在12月17日报道）。PubMed按入库日期检索，得到两篇相关方向的新文章：用大丝氨酸重组酶Bxb1改造裂殖酵母染色体的PNAS论文，以及讨论PASSIGE等整合酶插入技术用于CAR-T的综述。另附一篇此前未介绍过、与IS110直接相关的8月预印本作为背景。Crossref在本站环境中仍无法访问，可能漏掉最新预印本。内容依据PubMed和bioRxiv的摘要整理，未读全文；DOI取自这两个数据库的记录，未能逐一打开验证。",
  "en": "No new bridge RNA / IS110 bridge recombinase paper or preprint turned up for roughly the past 7 days (Dec. 15–22); the Dec. 16 IS110 preprint was covered on Dec. 17. PubMed searches by entry date found two new papers in related directions: a PNAS study using the large serine recombinase Bxb1 to rearrange fission yeast chromosomes, and a review covering integrase-based insertion (PASSIGE) for CAR-T cells. One August preprint directly about IS110, not shown here before, is added as background. Crossref still cannot be reached from this site's builder, so the newest preprints may be missed. Written from the PubMed and bioRxiv abstracts, not the full texts; DOIs come from those databases' records and could not be opened individually."
 },
 "items": [
  {
   "kind": "new", "date": "PNAS, e-pub 2026-12-17 (vol. 123, no. 51)",
   "tag_zh": "Bxb1 · 染色体臂交换 · 酵母", "tag_en": "Bxb1 · chromosome arm exchange · yeast",
   "title_zh": "PNAS：用Bxb1高效交换裂殖酵母的染色体臂，发现改变染色体结构会带来生长优势和生殖代价",
   "title_en": "PNAS: efficient Bxb1-mediated chromosome arm exchange in fission yeast shows that altered chromosome architecture brings a growth advantage and a reproductive cost",
   "zh": "浙江大学的Zhou、Shao等人利用大丝氨酸重组酶Bxb1，在裂殖酵母中高效交换整条染色体臂，构建出一系列着丝粒旁易位菌株。交换点选在基因稀少的着丝粒旁区域，以尽量减少对附近基因转录的干扰，从而单独考察“染色体结构”本身的作用。这些菌株的生长速度接近野生型，应激反应大体正常，基因组和转录组稳定；但在竞争培养中，所有易位菌株在丰富和基本培养基里都胜过亲本。代价出现在生殖上：易位菌株之间交配时减数分裂基本正常，与亲本杂交时育性下降，臂交换越多，缺陷越严重。意义：说明可编程重组工具已能用于整条染色体臂级别的工程，也为染色体重排如何推动生殖隔离提供了可控的实验体系。（正好呼应昨天遗传学课的易位与半不育。）",
   "en": "Dekun Zhou, Yangyang Shao and colleagues at Zhejiang University used the large serine recombinase Bxb1 to swap whole chromosome arms efficiently in fission yeast, building a series of pericentromeric translocation strains. Exchange points were placed in gene-poor regions beside the centromeres to limit effects on nearby transcription, isolating the effect of chromosome architecture itself. The strains grew at near-wild-type rates with largely normal stress responses and stable genomes and transcriptomes, yet every one outcompeted the parental strain in both rich and minimal media. The cost was reproductive: meiosis was largely intact when matched strains were crossed, but crosses with the parent were less fertile, more so with more extensive arm exchange. Why it matters: programmable recombination tools can now engineer whole chromosome arms, and the strains give a controlled system for studying how rearrangements promote reproductive isolation. (It also connects to yesterday's genetics lesson on translocations and semisterility.)",
   "links": [
    {"label": "DOI: 10.1073/pnas.2616309123 (PNAS)", "url": "https://doi.org/10.1073/pnas.2616309123"},
    {"label": "PubMed 43203694", "url": "https://pubmed.ncbi.nlm.nih.gov/43203694/"}
   ]
  },
  {
   "kind": "new", "date": "Immunotherapy, e-pub 2026-12-21",
   "tag_zh": "综述 · PASSIGE · CAR-T", "tag_en": "Review · PASSIGE · CAR-T",
   "title_zh": "《免疫治疗》综述：碱基编辑、先导编辑与PASSIGE整合酶插入如何提升实体瘤CAR-T的适应性",
   "title_en": "Immunotherapy review: how base editing, prime editing and PASSIGE integrase insertion could improve CAR-T fitness in solid tumours",
   "zh": "伊拉克多所大学的Hussein、Qurbani等人检索了2016至2026年的文献，评估不依赖DNA双链断裂的编辑技术如何改造CAR-T细胞。其中PASSIGE先用先导编辑写入一个着陆位点，再由位点特异的整合酶插入大段转基因。作者从低免疫原性、抗耗竭和代谢适应性三方面讨论，并比较核酸酶、碱基编辑和先导编辑平台的基因毒性、递送方式和临床成熟度。他们强调风险只是降低而非消除：碱基编辑有旁观者和脱靶脱氨，先导编辑效率因位点而异并可产生插入缺失，整合酶则可能作用于基因组中的“伪位点”。目前还没有临床产品在一个实体瘤平台中整合全部三方面。意义：为大片段插入工具在细胞治疗中的定位提供了参考，但这是综述，部分组合只是类推设想。",
   "en": "Safin Hussein, Karzan Qurbani and colleagues at several Iraqi universities searched the literature from 2016 to 2026 to assess how editing methods that avoid double-strand breaks could improve CAR-T cells. One is PASSIGE, in which prime editing writes a landing site and a site-specific integrase then inserts a large transgene. The review covers three aspects of fitness (low immunogenicity, resistance to exhaustion, and metabolism) and compares nuclease, base-editing and prime-editing platforms on genotoxicity, delivery and clinical maturity. The authors stress that risk is reduced, not removed: base editors cause bystander and off-target deamination, prime editing varies by locus and can leave small insertions and deletions, and integrases can act at pseudo-sites in the genome. No clinical product yet combines all three aspects in one solid-tumour platform. Why it matters: it helps place large-insertion tools within cell therapy, though it is a review and some of the combinations are proposed by analogy.",
   "links": [
    {"label": "DOI: 10.1080/1750743X.2026.2780529 (Immunotherapy)", "url": "https://doi.org/10.1080/1750743X.2026.2780529"},
    {"label": "PubMed 43221509", "url": "https://pubmed.ncbi.nlm.nih.gov/43221509/"}
   ]
  },
  {
   "kind": "context", "date": "bioRxiv, v2 2026-08-21",
   "tag_zh": "背景 · IS110 · 预印本（未经同行评审）", "tag_en": "Context · IS110 · Preprint (not peer reviewed)",
   "title_zh": "背景：伯克利团队发现天然IS110元件可从约1.5 kb一直扩展到约100 kb，并携带耐药基因",
   "title_en": "Context: a Berkeley team finds natural IS110 elements that grow from about 1.5 kb to about 100 kb and carry antimicrobial-resistance genes",
   "zh": "IS110通常被描述为约1.5 kb的紧凑元件，只含一个转座酶和一条bridge RNA。加州大学伯克利分校的Hu、Rubin等人结合高通量接头定位和大规模比较基因组学，重新界定了IS110在体内的边界，发现其大小是连续分布的，可扩展到约100 kb，而且这类扩展位点在细菌基因组中很普遍。实验证实，比已知范围更小和更大的天然IS110都有活性。大型元件偏好积累适应性“货物”，包括抗菌药耐药基因和重金属解毒系统，并富含质粒来源的DNA。边界和部分切除中间体显示，IS110的序列识别较灵活，最常见的是bridge RNA与DNA只有一半匹配。意义：这种宽松识别既解释了天然元件如何扩张，也提醒人们把IS110用作基因编辑工具时要重视“半匹配”带来的脱靶。",
   "en": "IS110 is usually described as a compact element of about 1.5 kb with one transposase and one bridge RNA. K. Hu, Benjamin Rubin and colleagues at UC Berkeley combined high-throughput junction mapping with large-scale comparative genomics to redraw its boundaries in living cells. They found a continuum of sizes up to about 100 kb, with expanded loci widespread across bacterial genomes, and experiments confirmed activity in natural IS110s both well below and well above the previously characterised range. The large ones tend to collect adaptive cargo, including antimicrobial-resistance genes and heavy-metal detoxification systems, and are enriched for plasmid-derived DNA. Their boundaries and partial excision products point to flexible sequence recognition, most often through half-matches between bridge RNA and DNA. Why it matters: this tolerance explains how natural elements grow, and warns that half-match off-targets need attention when IS110 is used as an editing tool.",
   "links": [
    {"label": "DOI: 10.64898/2026.08.14.744561 (bioRxiv)", "url": "https://doi.org/10.64898/2026.08.14.744561"},
    {"label": "bioRxiv v2", "url": "https://www.biorxiv.org/content/10.64898/2026.08.14.744561v2"}
   ]
  }
 ]
}
