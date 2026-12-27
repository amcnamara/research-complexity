import Forced
import Mathlib.Data.Finset.Max
import Mathlib.Data.Finset.Card
import Mathlib.Tactic.FinCases

/-! Restriction bound for the three-by-three array of forced keys in proof.md.
Use the original DAG restricted to selected rows and a full product of local
Bob symbols. Vertices, including inactive ones, and edges remain unchanged. -/

namespace Forced.Cover

abbrev R := Fin 3

/-- The rows of the array are ABC, ADD, EEC. -/
def key (r c : R) : Nat :=
  if r = 0 then c.val else
  if r = 1 then (if c = 0 then 0 else 3) else
  if c = 2 then 2 else 4

structure Piece (P : R → R → Prop) : Prop where
  rect : ∀ r c r' c', P r c → P r' c' → P r c'
  same : ∀ r c r' c', P r c → key r c = key r' c' → P r' c'

variable {P Q : R → R → Prop}

/-- Matching A and C connect the rows. -/
lemma Piece.allCols (h : Piece P) (cols : ∀ c, ∃ r, P r c) : ∀ r c, P r c := by
  have spread (r c) (p : P r c) (d) : P r d := by
    obtain ⟨s, q⟩ := cols d
    exact h.rect r c s d p q
  have center : ∀ c, P 0 c := by
    obtain ⟨r,p⟩ := cols 0
    fin_cases r
    · exact spread _ _ p
    · exact spread _ _ (h.same 1 0 0 0 p rfl)
    · exact spread _ _ (h.same 2 2 0 2 (spread _ _ p 2) rfl)
  intro r
  fin_cases r
  · exact center
  · exact spread _ _ (h.same 0 0 1 0 (center 0) rfl)
  · exact spread _ _ (h.same 0 2 2 2 (center 2) rfl)

/-- Matching D and E connect the columns. -/
lemma Piece.allRows (h : Piece P) (rows : ∀ r, ∃ c, P r c) : ∀ r c, P r c := by
  have spread (r c) (p : P r c) (s) : P s c := by
    obtain ⟨d, q⟩ := rows s
    exact h.rect s d r c q p
  apply h.allCols
  have middle : ∀ r, P r 1 := by
    obtain ⟨c,p⟩ := rows 0
    fin_cases c
    · exact spread _ _ (h.same 2 0 2 1 (spread _ _ p 2) rfl)
    · exact spread _ _ p
    · exact spread _ _ (h.same 1 2 1 1 (spread _ _ p 1) rfl)
  intro c
  fin_cases c
  · exact ⟨2, h.same 2 1 2 0 (middle 2) rfl⟩
  · exact ⟨0, middle 0⟩
  · exact ⟨1, h.same 1 1 1 2 (middle 1) rfl⟩

lemma Piece.split (p : Piece P) (q : Piece Q) (cover : ∀ r c, P r c ∨ Q r c) :
    (∀ r c, P r c) ∨ (∀ r c, Q r c) := by
  by_cases h : ∀ c, ∃ r, P r c
  · exact .inl (p.allCols h)
  push_neg at h
  obtain ⟨c,hc⟩ := h
  exact .inr (q.allRows (fun r => ⟨c, (cover r c).resolve_left (hc r)⟩))

variable {A B J T : Type} (D : Cover A B J T)

/-- An incoming slot is the root slot or a physical arc. -/
def dest : Option (J × Bool) → J ⊕ T
  | none => D.root
  | some (j,k) => D.child j k

def merge (v : J ⊕ T) : Prop :=
  ¬ ∀ e f, D.dest e = v → D.dest f = v → e = f

/-- Membership along an entire feasible root path. -/
inductive Visit (a : A) (b : B) : J ⊕ T → Prop where
  | start : Visit a b D.root
  | step {j k} : Visit a b (.inl j) → D.mem (D.child j k) a b → Visit a b (D.child j k)

variable {D} {a : A} {b : B} {v : J ⊕ T}

lemma Visit.inside (h : D.Visit a b v) : D.mem v a b := by
  cases h with
  | start => exact D.allPairs _ _
  | step _ hm => exact hm

lemma Visit.sink (h : D.Visit a b v) : ∃ t, D.Visit a b (.inr t) := by
  induction v using (measure D.rank).wf.induction with
  | h v ih =>
    cases v with
    | inr t => exact ⟨t,h⟩
    | inl j =>
      obtain ⟨k,hk⟩ := D.step j _ _ h.inside
      exact ih _ (D.down j k) (.step h hk)

lemma Visit.back (h : D.Visit a b v) (hm : ¬ D.merge v) {j k} (he : D.child j k = v) :
    D.Visit a b (.inl j) := by
  unfold merge at hm
  have unique := not_not.mp hm
  cases h with
  | start =>
    exact Option.noConfusion (unique none (some (j,k)) rfl he)
  | @step l bit prev _ =>
    have eq := unique (some (l,bit)) (some (j,k)) rfl he
    have : l = j := congrArg Prod.fst (Option.some.inj eq)
    exact this ▸ prev


variable {I : Type} {G : Cover (I × R) (I → R) J T} {extra : T → Prop}

/-- These are properties of the restricted rectangles, proved for the
displayed tables and designated sinks in proof.md. Keys are local to a block. -/
structure Pattern (G : Cover (I × R) (I → R) J T) (extra : T → Prop) : Prop where
  rect : ∀ w x b y d, G.mem w x b → G.mem w y d → G.mem w x d
  varies : ∀ t i r, ∃ s, ∀ b, b i = s → ¬ G.mem (.inr t) (i,r) b
  unique : ∀ t u i r d b c, ¬ extra t → ¬ extra u →
    G.mem (.inr t) (i,r) b → G.mem (.inr u) (i,d) c → key r (b i) = key d (c i) → t = u

def legal (U : Finset I) (fixed b : I → R) : Prop :=
  ∀ i, i ∉ U → b i = fixed i

def active (G : Cover (I × R) (I → R) J T) (U : Finset I) (fixed : I → R)
    (w : J ⊕ T) : Prop :=
  ∃ i ∈ U, ∃ r b, legal U fixed b ∧ G.mem w (i,r) b

variable {U : Finset I} {fixed : I → R} {w : J ⊕ T}

/-- No active extra sink, and no strictly lower-ranked active merge. -/
structure Clear (G : Cover (I × R) (I → R) J T) (extra : T → Prop)
    (U : Finset I) (fixed : I → R) (w : J ⊕ T) : Prop where
  sinks : ∀ t, G.active U fixed (.inr t) → ¬ extra t
  later : ∀ v, G.rank v < G.rank w → G.active U fixed v → ¬ G.merge v

lemma Clear.child (h : G.Clear extra U fixed w) {v} (lt : G.rank v < G.rank w) :
    G.Clear extra U fixed v :=
  ⟨h.sinks, fun u hu => h.later u (lt_trans hu lt)⟩

/-- Below the last active merge, all retained pairs of the same key
must visit every vertex containing any one of them. -/
lemma Pattern.follow (p : G.Pattern extra) (h : G.Clear extra U fixed w)
    {i} (hi : i ∈ U) {r d : R} {b c : I → R} (hb : legal U fixed b) (hc : legal U fixed c)
    (eq : key r (b i) = key d (c i)) (mem : G.mem w (i,r) b) :
    G.Visit (i,d) c w := by
  induction w using (measure G.rank).wf.induction with
  | h w ih =>
    cases w with
    | inr t =>
      obtain ⟨u,hu⟩ := (Visit.start (D := G) (a := (i,d)) (b := c)).sink
      have ht := h.sinks t ⟨i,hi,r,b,hb,mem⟩
      have hx := h.sinks u ⟨i,hi,d,c,hc,hu.inside⟩
      have he := p.unique t u i r d b c ht hx mem hu.inside eq
      exact he.symm ▸ hu
    | inl j =>
      obtain ⟨k,hk⟩ := G.step j _ _ mem
      have lt := G.down j k
      have nm := h.later _ lt ⟨i,hi,r,b,hb,hk⟩
      exact (ih _ lt (h.child lt) hk).back nm (j := j) (k := k) rfl

variable {i : I} {cols : R → I → R}

lemma Pattern.piece (p : G.Pattern extra) (h : G.Clear extra U fixed w)
    (hi : i ∈ U) (ok : ∀ c, legal U fixed (cols c)) (hit : ∀ c, cols c i = c) :
    Piece (fun r c => G.mem w (i,r) (cols c)) where
  rect := fun _ _ _ _ => p.rect w _ _ _ _
  same := by
    intro r c d e mem eq
    exact (p.follow h hi (ok c) (ok e) (by rw [hit, hit]; exact eq) mem).inside

lemma Pattern.noFull (p : G.Pattern extra) (h : G.Clear extra U fixed w)
    (hi : i ∈ U) (ok : ∀ c, legal U fixed (cols c)) (hit : ∀ c, cols c i = c)
    (full : ∀ r c, G.mem w (i,r) (cols c)) : False := by
  induction w using (measure G.rank).wf.induction with
  | h w ih =>
    cases w with
    | inr t =>
      obtain ⟨c,hc⟩ := p.varies t i 0
      exact hc _ (hit c) (full 0 c)
    | inl j =>
      have part (k) := p.piece (h.child (G.down j k)) hi ok hit
      have split := (part false).split (part true) (by
        intro r c
        obtain ⟨k,hk⟩ := G.step j _ _ (full r c)
        cases k
        · exact Or.inl hk
        · exact Or.inr hk)
      rcases split with l | r
      · exact ih _ (G.down j false) (h.child (G.down j false)) l
      · exact ih _ (G.down j true) (h.child (G.down j true)) r

/-- The Bob projection misses an entire local symbol on a touched
block. This is a statement about the vertex, including all its other rows. -/
lemma Pattern.missing (p : G.Pattern extra) (h : G.Clear extra U fixed w)
    (hi : i ∈ U) {r b} (mem : G.mem w (i,r) b) :
    ∃ s, ∀ c, legal U fixed c → c i = s → ∀ a, ¬ G.mem w a c := by
  by_contra! hfull
  choose f hf eq a ha using hfull
  exact p.noFull h hi hf eq ((p.piece h hi hf eq).allCols
    (fun s => ⟨r, p.rect w (i,r) b (a s) (f s) mem (ha s)⟩))


variable [Fintype J] [Fintype T]

def marked (G : Cover (I × R) (I → R) J T) (extra : T → Prop) (w : J ⊕ T) : Prop :=
  G.merge w ∨ ∃ t, w = .inr t ∧ extra t

lemma Pattern.select (p : G.Pattern extra) (u : U.Nonempty) (fixed : I → R) :
    ∃ w, G.marked extra w ∧ G.active U fixed w ∧
      ∃ i ∈ U, ∃ s, ∀ c, legal U fixed c → c i = s → ∀ a, ¬ G.mem w a c := by
  classical
  by_cases bad : ∃ t, G.active U fixed (.inr t) ∧ extra t
  · obtain ⟨t,ha,hx⟩ := bad
    refine ⟨.inr t, .inr ⟨t,rfl,hx⟩, ha, ?_⟩
    obtain ⟨i,hi,r,b,_,hm⟩ := ha
    obtain ⟨s,hs⟩ := p.varies t i r
    exact ⟨i,hi,s, fun c _ eq a mem => hs c eq (p.rect _ _ _ _ _ hm mem)⟩
  let pool := Finset.univ.filter (fun w =>
    G.active U fixed w ∧ (G.merge w ∨ w = G.root))
  have hp : pool.Nonempty := by
    obtain ⟨i,hi⟩ := u
    exact ⟨G.root, Finset.mem_filter.mpr ⟨Finset.mem_univ _,
      ⟨i,hi,0,fixed,fun _ _ => rfl,G.allPairs _ _⟩,.inr rfl⟩⟩
  obtain ⟨w,hw,least⟩ := pool.exists_min_image G.rank hp
  obtain ⟨ha,hm⟩ := (Finset.mem_filter.mp hw).2
  have clear : G.Clear extra U fixed w := by
    refine ⟨fun t at' ex => bad ⟨t,at',ex⟩, ?_⟩
    intro v lt av mv
    exact (Nat.not_le_of_lt lt) (least v (Finset.mem_filter.mpr
      ⟨Finset.mem_univ _,av,.inl mv⟩))
  refine ⟨w,?_,ha,?_⟩
  · rcases hm with mg | eq
    · exact .inl mg
    subst w
    obtain ⟨i,hi⟩ := u
    obtain ⟨s,hs⟩ := p.missing clear hi (G.allPairs (i,0) fixed)
    let c := Function.update fixed i s
    have ok : legal U fixed c := by
      intro j hj
      have ne : j ≠ i := fun eq => hj (eq.symm ▸ hi)
      exact Function.update_of_ne ne _ _
    exact (hs c ok (Function.update_self _ _ _) _ (G.allPairs (i,0) c)).elim
  · obtain ⟨i,hi,r,b,_,mem⟩ := ha
    exact ⟨i,hi,p.missing clear hi mem⟩

open scoped Classical in
noncomputable def liveMarks (G : Cover (I × R) (I → R) J T) (extra : T → Prop)
    (U : Finset I) (fixed : I → R) : Finset (J ⊕ T) :=
  Finset.univ.filter fun w => G.marked extra w ∧ G.active U fixed w

lemma mem_live : w ∈ G.liveMarks extra U fixed ↔
    G.marked extra w ∧ G.active U fixed w := by
  simp [liveMarks]

/-- Each restriction drops a different physical vertex. -/
theorem Pattern.charge (p : G.Pattern extra) (U : Finset I) (fixed : I → R) :
    U.card ≤ (G.liveMarks extra U fixed).card := by
  classical
  induction U using Finset.strongInductionOn generalizing fixed with
  | _ U ih =>
    by_cases u : U.Nonempty
    · obtain ⟨v,hv,av,i,hi,s,hs⟩ := p.select u fixed
      let next := Function.update fixed i s
      have sub (b) (hb : legal (U.erase i) next b) : legal U fixed b := by
        intro j hj
        rw [hb j (fun h => hj (Finset.mem_erase.mp h).2)]
        exact Function.update_of_ne (fun e : j = i => hj (e.symm ▸ hi)) _ _
      have lt : G.liveMarks extra (U.erase i) next ⊂ G.liveMarks extra U fixed := by
        constructor
        · intro w hw
          obtain ⟨mw,j,hj,r,b,hb,mem⟩ := mem_live.mp hw
          exact mem_live.mpr ⟨mw,j,(Finset.mem_erase.mp hj).2,r,b,sub b hb,mem⟩
        · intro le
          obtain ⟨_,j,_,r,b,hb,mem⟩ := mem_live.mp (le (mem_live.mpr ⟨hv,av⟩))
          have eq : b i = s := (hb i (by simp)).trans
            (Function.update_self _ _ _)
          exact hs b (sub b hb) eq (j,r) mem
      have ind := ih (U.erase i) (Finset.erase_ssubset hi) next
      have smaller := Finset.card_lt_card lt
      have size := Finset.card_erase_add_one hi
      omega
    · rw [Finset.not_nonempty_iff_eq_empty.mp u, Finset.card_empty]
      exact Nat.zero_le _


/-- Each merge consumes at least one additional arc. Every vertex
also consumes a slot, including the root with its special slot. -/
lemma slots (D : Cover A B J T) (M : Finset (J ⊕ T)) (hm : ∀ v ∈ M, D.merge v) :
    Fintype.card (J ⊕ T) + M.card ≤ 2 * Fintype.card J + 1 := by
  classical
  have first : ∀ v, ∃ e, D.dest e = v := by
    intro v
    rcases D.incoming v with eq | ⟨j,k,eq⟩
    · exact ⟨none,eq.symm⟩
    · exact ⟨some (j,k),eq⟩
  choose f hf using first
  have second : ∀ v : ↥M, ∃ e, D.dest e = v.val ∧ e ≠ f v.val := by
    intro v
    by_contra! h
    exact hm v.val v.property (fun e g he hg => (h e he).trans (h g hg).symm)
  choose g hg ne using second
  let pick : (J ⊕ T) ⊕ ↥M → Option (J × Bool) := Sum.elim f g
  have inj : Function.Injective pick := by
    have fg (x) (y : ↥M) (e : f x = g y) : False := by
      have eq : x = y.val := (hf _).symm.trans ((congrArg D.dest e).trans (hg _))
      exact ne y (e.symm.trans (congrArg f eq))
    rintro (x|x) (y|y) e
    · exact congrArg Sum.inl ((hf x).symm.trans ((congrArg D.dest e).trans (hf y)))
    · exact (fg x y e).elim
    · exact (fg y x e.symm).elim
    · exact congrArg Sum.inr (Subtype.ext ((hg x).symm.trans ((congrArg D.dest e).trans (hg y))))
  simpa [Fintype.card_sum, Fintype.card_prod, Nat.mul_comm] using
    Fintype.card_le_of_injective pick inj

/-- For S designated sinks and t independent blocks the original graph
has at least 2S - 1 + t vertices, regardless of overlaps and reuse. -/
theorem cornerBound [Fintype I] (G : Cover (I × R) (I → R) J T)
    (kept : Finset T) (p : G.Pattern (fun t => t ∉ kept)) :
    2 * kept.card + Fintype.card I ≤ Fintype.card (J ⊕ T) + 1 := by
  classical
  let M := Finset.univ.filter G.merge
  let X := Finset.univ \ kept
  have slots' := slots G M (fun _ hm => (Finset.mem_filter.mp hm).2)
  have bound := p.charge Finset.univ (fun _ => 0)
  rw [Finset.card_univ] at bound
  have incl : G.liveMarks (fun t => t ∉ kept) Finset.univ (fun _ => 0) ⊆
      M ∪ X.image (Sum.inr (α := J)) := by
    intro w hw
    rcases (mem_live.mp hw).1 with m | ⟨t, rfl, ht⟩
    · exact Finset.mem_union_left _ (Finset.mem_filter.mpr ⟨Finset.mem_univ _,m⟩)
    · exact Finset.mem_union_right _ (Finset.mem_image.mpr
        ⟨t,Finset.mem_sdiff.mpr ⟨Finset.mem_univ _,ht⟩,rfl⟩)
  have count : Fintype.card I ≤ M.card + X.card :=
    bound.trans ((Finset.card_le_card incl).trans
      ((Finset.card_union_le _ _).trans (Nat.add_le_add_left Finset.card_image_le _)))
  have partition : X.card + kept.card = Fintype.card T :=
    (Finset.card_sdiff_add_card_eq_card (Finset.subset_univ kept)).trans Finset.card_univ
  rw [Fintype.card_sum] at slots' ⊢
  omega

#print axioms Forced.Cover.cornerBound
end Forced.Cover
