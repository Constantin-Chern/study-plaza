# Research watch: Bridge RNA / bridge recombinases and related programmable large-DNA editing.
# First edition (2026-12-17): 1 new item + a catch-up of the key 2025-2026 papers.
RESEARCH = {
 "topic_zh": "Bridge RNA 与可编程大片段基因组编辑",
 "topic_en": "Bridge RNA and programmable large-DNA genome editing",
 "note": {
  "zh": "这是“前沿追踪”的第一期。每天报告过去约7天内新出现的 Bridge RNA（桥RNA）/IS110家族桥重组酶论文与预印本，以及相关方向（CRISPR相关转座酶CAST、大丝氨酸重组酶/PASTE、R2逆转录转座子、seekRNA等）。今天只有1篇真正的新预印本（标“新”），因此附上2025–2026年最关键的7篇文章作为入门背景（标“背景”），以后不再重复。预印本未经同行评审。本期内容依据论文摘要和机构新闻稿整理，具体数字请以原文为准。",
  "en": "This is the first Research Watch. Each day it reports papers and preprints from roughly the past 7 days on bridge RNAs / IS110-family bridge recombinases and related directions (CRISPR-associated transposases, large serine recombinases/PASTE, R2 retrotransposons, seekRNA and others). Today there is one genuinely new preprint (marked New), so the seven most important 2025–2026 papers follow as background (marked Context) and will not be repeated. Preprints are not peer reviewed. This edition is written from abstracts and institutional press releases; check exact numbers against the papers."
 },
 "items": [
  {
   "kind": "new", "date": "2026-12-16 (bioRxiv)",
   "tag_zh": "机制/工具 · 预印本", "tag_en": "Mechanism / tool · preprint",
   "title_zh": "回到“始祖”IS110元件：桥RNA的配对“读框”可以移动，用于放线菌菌株改造",
   "title_en": "Revisiting the founding IS110 element: a shiftable bridge-RNA pairing register, used to engineer actinobacteria",
   "zh": "IS110家族因桥RNA引导的重组而出名，但家族的“始祖”IS110本身一直没被认真研究。Zhong等人（共9位作者）重新厘清了IS110的边界，发现其环状供体模拟物偏好整合到基因组中的多聚C靶点；其重组酶有少见的DDDD催化基序和一段可能接触DNA的延长卷曲螺旋连接区。最有意思的是：改写桥RNA的靶结合环时，RNA与DNA的配对“读框”（register）可以平移，相当于识别窗口可调，这是设计桥RNA时一个新的自由度。作者还把生物合成通路稳定地整合进放线菌染色体，并通过改变插入位点筛到高产菌株。意义：放线菌是抗生素的主要来源，而它们一向难以做遗传操作。未经同行评审。",
   "en": "The IS110 family is famous for bridge-RNA-guided recombination, yet IS110 itself, the family's founding member, has barely been studied. Zhong et al. (9 authors) redefine IS110's boundaries and find that a circular donor mimic preferentially integrates into genomic poly-C targets; the recombinase has an unusual DDDD catalytic motif and an extended coiled-coil linker predicted to contact DNA. Most interesting: when the bridge RNA's target-binding loop is reprogrammed, the RNA–DNA pairing register can shift, giving a tunable recognition window and a new design dimension for bridge RNAs. They also stably integrate biosynthetic pathways into actinobacterial chromosomes and find high producers by varying the insertion site. Why it matters: actinobacteria make most antibiotics but are hard to engineer. Not peer reviewed.",
   "links": [
    {"label": "DOI: 10.64898/2026.12.16.774488 (bioRxiv)", "url": "https://doi.org/10.64898/2026.12.16.774488"}
   ]
  },
  {
   "kind": "context", "date": "Science 2025-09 online / 2026-03 print",
   "tag_zh": "人类细胞 · 里程碑", "tag_en": "Human cells · milestone",
   "title_zh": "Arc研究所：桥重组酶ISCro4在人类基因组中实现兆碱基级重排",
   "title_en": "Arc Institute: bridge recombinase ISCro4 performs megabase-scale rearrangements of the human genome",
   "zh": "Perry、Hsu等人从72个天然桥重组酶系统中筛出在人类细胞中最活跃的ISCro4，通过改造桥RNA和对重组酶做深度突变扫描，把插入效率提高到约20%，全基因组特异性最高82%；还实现了最长0.93 Mb的染色体内倒位和切除，并在质粒模型中切除了弗里德赖希共济失调相关的重复扩增序列和BCL11A增强子。这篇论文把桥RNA从细菌带到人类基因组，是整个方向的基准。",
   "en": "Perry, Hsu and colleagues screened 72 natural bridge systems and picked ISCro4 as the most active in human cells. Engineering the bridge RNA and deep mutational scanning of the recombinase raised insertion efficiency to about 20% with genome-wide specificity up to 82%; they also inverted and excised up to 0.93 Mb within a chromosome and, in plasmid models, removed Friedreich's-ataxia repeat expansions and the BCL11A enhancer. This paper moved bridge RNAs from bacteria into the human genome and is the field's benchmark.",
   "links": [
    {"label": "DOI: 10.1126/science.adz0276", "url": "https://doi.org/10.1126/science.adz0276"},
    {"label": "EurekAlert 新闻稿", "url": "https://www.eurekalert.org/news-releases/1099117"}
   ]
  },
  {
   "kind": "context", "date": "Science 2026-03-12",
   "tag_zh": "人类细胞 · 结构", "tag_en": "Human cells · structure",
   "title_zh": "Jinek实验室：ISCro4在人类细胞中高效工作，可用全RNA递送",
   "title_en": "Jinek lab: ISCro4 is highly active in human cells and works with all-RNA delivery",
   "zh": "苏黎世大学Pelea、Jinek等人独立证明ISCro4在人类细胞中高度活跃，并给出解释其高活性的结构信息。用质粒或全RNA递送，ISCro4可完成数千碱基的切除和倒位，供体DNA插入效率超过6%；文中也系统评估了特异性和脱靶。全RNA递送很关键，因为这更接近临床可用的形式。",
   "en": "Pelea, Jinek and colleagues (University of Zurich) independently showed that ISCro4 is highly active in human cells and gave structural insight into why. With plasmid or all-RNA delivery it performs multi-kilobase excisions and inversions and inserts donor DNA at genomic sites at over 6% efficiency; specificity and off-targets were assessed. All-RNA delivery matters because it is closer to a clinically usable format.",
   "links": [
    {"label": "DOI: 10.1126/science.adz1884", "url": "https://doi.org/10.1126/science.adz1884"}
   ]
  },
  {
   "kind": "context", "date": "Nature Communications 2026-06-06",
   "tag_zh": "人类细胞 · 基因治疗", "tag_en": "Human cells · gene therapy",
   "title_zh": "改造IS621（enIS621–tebRNA）在人类细胞中无痕插入千碱基级片段，效率最高27.75%",
   "title_en": "Engineered IS621 (enIS621–tebRNA) inserts kilobase cargo scarlessly in human cells at up to 27.75%",
   "zh": "南京师范大学、上海科技大学等团队对最早报道的桥重组酶IS621及其桥RNA做理性改造，得到enIS621–tebRNA，在多种人类细胞中实现定点、无痕的千碱基级DNA插入，效率最高27.75%；并完成了CD19 CAR在T细胞治疗相关位点的功能性插入，以及凝血因子IX基因（血友病B）的定点整合。这表明除了ISCro4，最初的IS621也能被改造成人类细胞工具。",
   "en": "Teams from Nanjing Normal University, ShanghaiTech and others rationally engineered IS621, the first reported bridge recombinase, and its bridge RNA into enIS621–tebRNA. It gives site-specific, scarless kilobase insertions across several human cell types at up to 27.75%, a functional CD19 CAR knock-in at T-cell-therapy loci, and site-specific integration of the Factor IX gene (hemophilia B). So the original IS621, not only ISCro4, can be turned into a human-cell tool.",
   "links": [
    {"label": "DOI: 10.1038/s41467-026-74164-z", "url": "https://doi.org/10.1038/s41467-026-74164-z"}
   ]
  },
  {
   "kind": "context", "date": "Trends in Biotechnology 2026-08-19",
   "tag_zh": "植物 · AI辅助改造", "tag_en": "Plants · AI-assisted engineering",
   "title_zh": "高彩霞团队：AI辅助进化的ISCro4在水稻中实现最长315 kb的倒位，并可单个AAV递送",
   "title_en": "Gao Caixia lab: AI-evolved ISCro4 makes up to 315-kb inversions in rice and fits in a single AAV",
   "zh": "中科院遗传发育所高彩霞团队通过理性突变和AI辅助定向进化，把桥重组酶系统活性提高最多29.8倍；在再生水稻中实现1.8–315 kb的精确缺失、插入和倒位，稳定编辑效率最高23.9%，并用315 kb倒位把启动子“搬”到OsHIS1基因前，得到抗除草剂水稻。紧凑的ISCro4（<350个氨基酸）还能和桥RNA一起装进单个AAV载体，在哺乳动物细胞中编辑。",
   "en": "Gao Caixia's group (CAS Institute of Genetics and Developmental Biology) used rational mutagenesis plus AI-assisted directed evolution to raise bridge-recombinase activity up to 29.8-fold. In regenerated rice they made precise 1.8–315 kb deletions, insertions and inversions at up to 23.9% stable efficiency, and a 315-kb inversion that rewired a promoter onto OsHIS1 produced herbicide-resistant rice. The compact ISCro4 (<350 aa) also fits with its bridge RNA in a single AAV for mammalian-cell editing.",
   "links": [
    {"label": "DOI: 10.1016/j.tibtech.2026.07.025", "url": "https://doi.org/10.1016/j.tibtech.2026.07.025"},
    {"label": "CAS 新闻稿", "url": "https://english.cas.cn/newsroom/research-news/202608/t20260826_1188823.shtml"}
   ]
  },
  {
   "kind": "context", "date": "Molecular Cell 2026-06 / 07",
   "tag_zh": "机制争论", "tag_en": "Mechanism debate",
   "title_zh": "IS110到底是“剪切粘贴”还是“复制粘贴”？天津工生所提出双通路模型",
   "title_en": "Cut or copy? A Tianjin team proposes a two-pathway model for IS110 transposition",
   "zh": "早期模型认为桥RNA同时配对供体和靶点、在一个联会复合体中完成双链交换（类似“剪切粘贴”）。中科院天津工业生物技术所Sun、Xue等人用Caloranaerobacter azorensis的IS110发现两条独立通路：一条依赖桥RNA，通过顶链切除再连接把元件切出，整合主要靠顶链插入；另一条由截短的靶结合环RNA与桥RNA配合，直接把顶链转移到新靶点。两条通路都保留原拷贝。NIH的Dyda在同期评论中称这挑战了“剪切粘贴”模型。理解这一点对减少意外产物很重要。",
   "en": "The early model had the bridge RNA pair donor and target together and swap both strands in one synaptic complex, cut-and-paste style. Using an IS110 from Caloranaerobacter azorensis, Sun, Xue and colleagues (CAS Tianjin Institute of Industrial Biotechnology) find two independent pathways: one bridge-RNA-dependent, excising the element by top-strand excision and rejoining, with integration mostly by top-strand insertion; another in which a truncated target-binding-loop RNA cooperates with the bridge RNA to transfer the top strand directly to a new target. Both keep the original copy. NIH's Fred Dyda's accompanying preview says this challenges cut-and-paste. Getting this right matters for avoiding unintended products.",
   "links": [
    {"label": "DOI: 10.1016/j.molcel.2026.05.009", "url": "https://doi.org/10.1016/j.molcel.2026.05.009"},
    {"label": "Preview (Dyda): 10.1016/j.molcel.2026.06.020", "url": "https://doi.org/10.1016/j.molcel.2026.06.020"}
   ]
  },
  {
   "kind": "context", "date": "bioRxiv 2026-09-02",
   "tag_zh": "安全性/脱靶 · 预印本", "tag_en": "Safety / off-target · preprint",
   "title_zh": "“半匹配”重组：只要桥RNA的一半配对就能切除和脱靶插入",
   "title_en": "\"Half-match\" recombination: matching only half the bridge RNA is enough for excision and off-target insertion",
   "zh": "Xie、Patel等人在无细胞转录–翻译体系中重建IS621反应，发现它主要切出单链环、供体位点保持完整（支持“复制粘贴”）；而且切除只需供体臂识别，不依赖靶序列互补——只匹配桥RNA一半的底物就够了，作者称之为“半匹配”重组。插入中也存在半匹配活性，并能解释一项已发表人类细胞编辑实验中的一部分脱靶。这对把桥RNA用于治疗的特异性评估是重要提醒。未经同行评审。",
   "en": "Xie, Patel and colleagues rebuilt IS621 reactions in a cell-free transcription–translation system. IS621 mostly excises a single-stranded circle and leaves the donor site intact (copy-and-paste), and excision needs only donor-arm recognition, not target complementarity: a substrate matching half the bridge RNA suffices, which they call half-match recombination. Half-match activity also occurs during insertion and accounts for part of the off-targets in a published human-cell editing experiment. An important caution for therapeutic specificity. Not peer reviewed.",
   "links": [
    {"label": "DOI: 10.64898/2026.08.31.748434 (bioRxiv)", "url": "https://doi.org/10.64898/2026.08.31.748434"}
   ]
  },
  {
   "kind": "context", "date": "bioRxiv 2026-04-29",
   "tag_zh": "细菌/微生物组 · 预印本", "tag_en": "Bacteria / microbiome · preprint",
   "title_zh": "桥重组酶改写细菌基因组：142 kb插入、2.3 Mb倒位与“可编程水平基因转移”",
   "title_en": "Bridge recombinase rewrites bacterial genomes: 142-kb insertions, 2.3-Mb inversions and programmable horizontal gene transfer",
   "zh": "Patel等22位作者在大肠杆菌中实现>90%效率的142 kb插入、2.3 Mb倒位和50 kb通路级切除；用同一个直系同源酶和桥RNA编辑了跨5个门的细菌分离株和两个人类肠道菌群的多种成员；还解决了共表达桥RNA之间的串扰，建立“查找并替换”式的TRADE编辑，实现染色体通路的捕获和跨门转移。意义：为改造微生物组提供了通用工具。未经同行评审。",
   "en": "Patel and 21 co-authors achieved 142-kb insertions at >90% efficiency, 2.3-Mb inversions and 50-kb pathway excisions in E. coli; with one ortholog and bridge RNA they edited isolates from five phyla and members of two human gut communities; and by overcoming cross-talk between co-expressed bridge RNAs they built search-and-replace TRADE editing, capturing chromosomal pathways and moving them between phyla. Why it matters: a general tool for rewriting microbiomes. Not peer reviewed.",
   "links": [
    {"label": "DOI: 10.64898/2026.04.29.721476 (bioRxiv)", "url": "https://doi.org/10.64898/2026.04.29.721476"}
   ]
  }
 ]
}
