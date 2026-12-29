import Pack

namespace TwoMissing
open Finset PrescribedLoss

abbrev Word := Finset ℕ

structure Graph (k : ℕ) where
  out : ℕ → Finset ℕ
  pred : ℕ → Finset ℕ
  order : ∀ i j, j ∈ out i → i < j ∧ j < k
  cover : ∀ i j, j ∈ out i → i ∈ pred j
  left : ∀ i, (out i).card ≤ 2
  right : ∀ j, (pred j).card ≤ 2

theorem greedy (B : ℕ → Finset ℕ) (few : ∀ i, (B i).card ≤ 3)
    (s : Finset ℕ) :
    ∃ c : ℕ → ℕ, ∀ i ∈ s, c i < 4 ∧
      ∀ p ∈ s, i < p → p ∈ B i → c i ≠ c p := by
  induction s using Finset.induction_on_min with
  | h0 => exact ⟨fun _ => 0, by simp⟩
  | step i s lt ih =>
    obtain ⟨c,hc⟩ := ih
    have avail : ∃ a ∈ range 4, a ∉ (B i).image c := by
      by_contra! none
      have sub : range 4 ⊆ (B i).image c := none
      have bad := (card_le_card sub).trans (card_image_le.trans (few i))
      rw [card_range] at bad
      omega
    obtain ⟨a,ha,miss⟩ := avail
    refine ⟨fun p => if p = i then a else c p, ?_⟩
    intro u hu
    rcases mem_insert.mp hu with rfl|u'
    · refine ⟨by simpa using mem_range.mp ha, ?_⟩
      intro p _ l h
      simp only [if_pos rfl, if_neg (ne_of_gt l)]
      exact fun eq => miss (mem_image.mpr ⟨p,h,eq.symm⟩)
    · have l := lt u u'
      refine ⟨by simpa only [if_neg (ne_of_gt l)] using (hc u u').1, ?_⟩
      intro p hp up pb
      have ip := l.trans up
      simp only [if_neg (ne_of_gt l),if_neg (ne_of_gt ip)]
      exact (hc u u').2 p ((mem_insert.mp hp).resolve_left (ne_of_gt ip)) up pb

namespace Graph
variable {k : ℕ} (g : Graph k)

def sources := (range k).filter (fun i => (g.out i).Nonempty)

def dest (i : ℕ) : ℕ :=
  if h : (g.out i).Nonempty then (g.out i).min' h else 0

theorem first {i : ℕ} (a : i ∈ g.sources) : g.dest i ∈ g.out i := by
  have h := (mem_filter.mp a).2
  rw [dest, dif_pos h]
  exact min'_mem _ _

theorem earliest {i j : ℕ} (e : j ∈ g.out i) : g.dest i ≤ j := by
  have h : (g.out i).Nonempty := ⟨j,e⟩
  rw [dest,dif_pos h]
  exact min'_le _ _ e

def avoid (i : ℕ) :=
  insert (g.dest i) ((g.out i).biUnion fun j => (g.pred j).erase i)

theorem few (i : ℕ) : (g.avoid i).card ≤ 3 := by
  have one := sum_le_card_nsmul (g.out i) (fun j => ((g.pred j).erase i).card) 1 (by
    intro j h
    simp only [card_erase_of_mem (g.cover i j h)]
    have := g.right j
    omega)
  rw [nsmul_eq_mul,Nat.cast_id,mul_one] at one
  exact (card_insert_le _ _).trans (Nat.add_le_add_right
    (card_biUnion_le.trans (one.trans (g.left i))) 1)

def cls (c : ℕ → ℕ) (a : ℕ) := g.sources.filter (fun i => c i = a)

def Proper (c : ℕ → ℕ) :=
  ∀ i ∈ g.sources, c i < 4 ∧
    ∀ p ∈ g.sources, i < p → p ∈ g.avoid i → c i ≠ c p

theorem pairing {c : ℕ → ℕ} (hc : g.Proper c) (a : ℕ) :
    ∀ i ∈ g.cls c a, i < g.dest i ∧ g.dest i < k ∧ g.dest i ∉ g.cls c a := by
  intro i h
  obtain ⟨m,v⟩ := mem_filter.mp h
  obtain ⟨l,r⟩ := g.order _ _ (g.first m)
  refine ⟨l,r,?_⟩
  intro bad
  obtain ⟨n,w⟩ := mem_filter.mp bad
  exact (hc i m).2 _ n l (mem_insert_self _ _) (v.trans w.symm)

/-- Prefix weights can count just the sources with an internal arc. -/
def mass (a b : ℕ) :=
  (g.sources.filter (fun i => a ≤ i ∧ g.dest i < b)).card

structure Budget (V : ℕ → ℕ) : Prop where
  pos : ∀ a, 1 ≤ V a
  append : ∀ a b, a < b → V a * (g.mass a b + 1) ≤ V b

theorem bound (c : ℕ → ℕ) (a : ℕ) {V : ℕ → ℕ} (v : g.Budget V) :
    Pack.best (g.cls c a) g.dest k ≤ V k := by
  suffices h : ∀ b n, Pack (g.cls c a) g.dest b n → n ≤ V b from
    h k _ (Pack.attains _ _ _)
  intro b n pack
  induction pack with
  | base p => exact v.pos p
  | @step l r w _ lt ih =>
    refine le_trans (Nat.mul_le_mul ih (Nat.add_le_add_right ?_ 1)) (v.append l r lt)
    apply card_le_card
    intro i h
    obtain ⟨m,p⟩ := mem_filter.mp h
    exact mem_filter.mpr ⟨(mem_filter.mp m).1,p⟩

/-- A first gain at i cannot have every gain before j forbidden at j.
There is no terminal drop assumption, even for the later destination. -/
def Protect (S : Finset Word) (i : ℕ) :=
  ∀ X ∈ S, ∀ Y ∈ S, ∀ j ∈ g.out i,
    (∀ p < i, p ∈ X ↔ p ∈ Y) → i ∉ X → i ∈ Y →
    (∀ p < j, p ∉ X → p ∈ Y → j ∈ g.out p) → False

theorem mask {c : ℕ → ℕ} (hc : g.Proper c) {a : ℕ} {T : Finset Word}
    (leg : Legal (arcs (g.cls c a) g.dest) (T.image (fun X => X ∩ g.cls c a))) :
    ∀ i ∈ g.cls c a, g.Protect T i := by
  intro i hi X x Y y j e agree zero one all
  obtain ⟨m,v⟩ := mem_filter.mp hi
  have l := (g.pairing hc a i hi).1
  apply leg _ (mem_image_of_mem _ x) _ (mem_image_of_mem _ y)
    i (g.dest i) ⟨hi,rfl⟩ l
  · intro p hp
    simp only [mem_inter,agree p hp]
  · intro p hp
    simp only [mem_inter]
    constructor
    · rintro ⟨no,yes,z⟩
      obtain ⟨n,w⟩ := mem_filter.mp z
      have loss : p ∉ X := fun hx => no ⟨hx,z⟩
      have ep := all p (hp.trans_le (g.earliest e)) loss yes
      rcases lt_trichotomy p i with lt | eq | gt
      · exact False.elim (loss ((agree p lt).mpr yes))
      · exact eq
      · have b : p ∈ g.avoid i := mem_insert_of_mem
          (mem_biUnion.mpr ⟨j,e,mem_erase.mpr ⟨gt.ne',g.cover _ _ ep⟩⟩)
        exact False.elim ((hc i m).2 p n gt b (v.trans w.symm))
    · rintro rfl
      exact ⟨fun t => zero t.1,one,hi⟩

theorem thin {c : ℕ → ℕ} (hc : g.Proper c) (a : ℕ)
    {V : ℕ → ℕ} (v : g.Budget V) (S : Finset Word) :
    ∃ T ⊆ S, (∀ i ∈ g.cls c a, g.Protect T i) ∧ S.card ≤ V k ^ 24 * T.card := by
  let A := g.cls c a
  have pair := g.pairing hc a
  let u : Input k := ⟨A,g.dest,Pack.time A g.dest,Pack.monoTime _ _,pair,
    fun l r lr _ => Pack.localMass pair l r lr⟩
  let maskX := fun X : Word => X ∩ A
  let f := fun X => shade u.layout (maskX X)
  obtain ⟨w,_,size⟩ := populous S (colors u.layout) f
    (fun X _ => maps _ _) ⟨_,maps _ ∅⟩
  let T := S.filter (fun X => f X = w)
  refine ⟨T, filter_subset _ _, g.mask hc ?_,size.trans (Nat.mul_le_mul_right _ ?_)⟩
  · have sub : T.image maskX ⊆ (S.image maskX).filter (fun X => shade u.layout X = w) := by
      intro X h
      obtain ⟨Y,y,rfl⟩ := mem_image.mp h
      obtain ⟨hy,eq⟩ := mem_filter.mp y
      exact mem_filter.mpr ⟨mem_image_of_mem _ hy,eq⟩
    intro X x Y y
    exact legalShade u.layout _ w X (sub x) Y (sub y)
  · apply (colorCount u.layout).trans
    change 2^(8*(3*Pack.time A g.dest k)) ≤ _
    rw [show 8*(3*Pack.time A g.dest k) = Pack.time A g.dest k * 24 by omega,pow_mul]
    exact Nat.pow_le_pow_left ((Pack.lowerPow A g.dest k).trans (g.bound c a v)) _

theorem refineAll {c : ℕ → ℕ} (hc : g.Proper c) {V : ℕ → ℕ} (v : g.Budget V)
    (S : Finset Word) (n : ℕ) :
    ∃ T ⊆ S, (∀ i ∈ g.sources, c i < n → g.Protect T i) ∧
      S.card ≤ (V k ^ 24)^n * T.card := by
  induction n with
  | zero => exact ⟨S,Subset.rfl,by simp,by simp⟩
  | succ n ih =>
    obtain ⟨U,sub,old,h⟩ := ih
    obtain ⟨T,st,ok,b⟩ := g.thin hc n v U
    refine ⟨T,Subset.trans st sub,?_,?_⟩
    · intro i e l
      rcases Nat.lt_or_eq_of_le (Nat.le_of_lt_succ l) with lt|eq
      · intro X x Y y
        exact old i e lt X (st x) Y (st y)
      · exact ok i (mem_filter.mpr ⟨e,eq⟩)
    · rw [pow_succ,Nat.mul_assoc]
      exact h.trans (Nat.mul_le_mul_left _ b)

theorem twoMissing {V : ℕ → ℕ} (v : g.Budget V) :
    ∃ T ⊆ (range k).powerset, (∀ i, g.Protect T i) ∧ 2^k ≤ V k ^ 96 * T.card := by
  obtain ⟨c,hc⟩ := greedy g.avoid g.few g.sources
  obtain ⟨T,sub,ok,h⟩ := g.refineAll hc v (range k).powerset 4
  rw [card_powerset,card_range,← pow_mul] at h
  refine ⟨T,sub,?_,h⟩
  intro i X x Y y j e
  have m : i ∈ g.sources := mem_filter.mpr ⟨mem_range.mpr
    ((g.order _ _ e).1.trans (g.order _ _ e).2),j,e⟩
  exact ok i m (hc i m).1 X x Y y j e

#print axioms greedy
#print axioms few
#print axioms pairing
#print axioms bound
#print axioms mask
#print axioms thin
#print axioms refineAll
#print axioms twoMissing
end Graph
end TwoMissing
