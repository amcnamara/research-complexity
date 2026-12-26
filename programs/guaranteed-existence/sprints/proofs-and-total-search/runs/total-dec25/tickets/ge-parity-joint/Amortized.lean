import Hull

/-! Pay once for the union of queried rows of each term. Only the
intersection with a processed group is charged at that step. -/
namespace Joint
open Residual Pointers Extra GroupsBound Finset
open scoped Classical
variable {t a b d n : ℕ} {G : List (Group t)} {S : Group t}
variable {w : Tag t} {Z : List (Tag t)} {U C : Finset (Tag t)}

def Preserved (w : Tag t) (Z : List (Tag t)) (G : List (Group t)) (S : Group t)
    (g : Input t → ℤ) :=
  ∀ A ∈ G, ∀ i ∈ A, i ∉ S → ∀ y, SingleRow i y → readAt y w = 0 →
    (∀ z ∈ Z, readAt y z = 0) → ∀ x, g (x+y) = g x

theorem preserved {g : Input t → ℤ} (seen : Sees w Z S g) : Preserved w Z G S g := by
  intro _ _ i _ free y hy hw hz x
  apply seen
  · funext j; simp [read_add,hw]
  · intro z h; funext j; simp [read_add,hz z h]
  · intro j hj
    have ne : j ≠ i := fun e => free (e ▸ hj)
    simp [(hy j ne).2]

theorem disjoint_count (ans : Tag t) (split : SplitRows (a+Z.length) G)
    (g : Input t → ℤ) (keep : Preserved w Z G S g)
    (out : ∀ u ∈ U, u ∉ C → (if u = w then ans else u) ∉ hull w Z)
    (cost : S.card < a * (G.length - C.card)) :
    ∑ x, weight (boost w ans) G U 0 x * g x = 0 := by
  induction G generalizing g U C S with
  | nil => simp at cost
  | cons A G ih =>
    obtain ⟨size,disj,tail⟩ := split
    rw [List.length_cons] at cost
    simp only [weight,zero_mul,sub_zero,sum_mul]
    rw [sum_comm]
    apply sum_eq_zero
    intro u hu
    have next : Preserved w Z G (S \ A) (fun x => boost w ans A u x * g x) := by
      intro B hB i hi unused y hy hw hz x
      have free : i ∉ A := fun h => disjoint_left.mp (disj B hB) h hi
      have old : i ∉ S := fun h => unused (mem_sdiff.mpr ⟨h,free⟩)
      simp only [local_boost w ans A u i y hy free,keep B (List.mem_cons_of_mem _ hB) i hi old y hy hw hz]
    have smaller : ∀ v ∈ U.erase u, v ∉ C.erase u → (if v = w then ans else v) ∉ hull w Z := by
      intro v hv h
      obtain ⟨ne,mem⟩ := mem_erase.mp hv
      exact out v mem (fun e => h (mem_erase.mpr ⟨ne,e⟩))
    by_cases pay : (S \ A).card < a * (G.length - (C.erase u).card)
    · simp_rw [mul_comm (boost w ans A u _) (weight (boost w ans) G _ _ _),mul_assoc]
      exact ih tail _ next smaller pay
    have no : u ∉ C := by
      intro h
      have pos := card_pos.mpr (show C.Nonempty from ⟨u,h⟩)
      rw [card_erase_of_mem h,show G.length - (C.card-1) = G.length+1-C.card by omega] at pay
      exact pay (lt_of_le_of_lt (card_le_card sdiff_subset) cost)
    rw [erase_eq_of_not_mem no] at pay
    have step : a * (G.length+1-C.card) ≤ a * (G.length-C.card)+a := by
      rw [← Nat.mul_succ]
      exact Nat.mul_le_mul_left _ (by omega)
    have few : (A ∩ S).card < a := by
      have e := card_sdiff_add_card_inter S A
      rw [inter_comm S A] at e
      omega
    let z := if u = w then ans else u
    have outside : z ∉ hull w Z := out u hu no
    obtain ⟨T,ht,make⟩ := outside_free outside
    have some : ∃ i ∈ A, i ∉ S ∧ i ∉ T := by
      by_contra none
      have sub : A ⊆ (A ∩ S) ∪ T := by
        intro i hi
        by_cases e : i ∈ S
        · exact mem_union_left _ (mem_inter.mpr ⟨hi,e⟩)
        exact mem_union_right _ (Classical.byContradiction fun h => none ⟨i,hi,e,h⟩)
      have le := (card_le_card sub).trans (card_union_le _ _)
      omega
    obtain ⟨i,hi,free,ok⟩ := some
    have factor (x : Input t) : boost w ans A u x =
        H A z x * (if u = w then H A w x else 1) := by
      by_cases h : u = w <;> simp [boost,z,h]
    simp_rw [factor,mul_assoc]
    apply cancel A i hi z
    intro c
    obtain ⟨y,hy,hit,hw,hz⟩ := make i ok c
    refine ⟨y,hy,hit,?_⟩
    intro x
    have own : H A w (x+y) = H A w x := by simp [H,read_add,hw]
    simp only [own,keep A (by simp) i hi free y hy hw hz,
      local_weight (local_boost w ans) G _ _ i y hy (fun B hb => disjoint_left.mp (disj B hb) hi)]

theorem center_mem (w : Tag t) (Z : List (Tag t)) : w ∈ hull w Z := by
  induction Z with
  | nil => simp [hull]
  | cons _ _ ih => rw [hull]; exact mem_union_left _ ih

/-- After removing the answer, charge at most one fewer exceptional
tag per summand. The multiplier at the shared observation stays fixed. -/
theorem grouped_general {I : Type} [Fintype I]
    (split : SplitRows (a+n) G) (num : G.length = b+(2^n-1)) (cost : d < a*b)
    (g : I → Input t → ℤ) (f : Input t → ℤ)
    (seen : ∀ l, ∃ (Z : List (Tag t)) (S : Group t),
      Z.length = n ∧ S.card ≤ d ∧ Sees w Z S (g l))
    (expand : ∀ x, f x = ∑ l, g l x)
    {u : Tag t} (good : ∀ x, f x ≠ 0 → Valid x u) :
    ∑ x, weight H G univ 1 x * f x = 0 := by
  have eq (x : Input t) : weight H G univ 1 x * f x =
      weight (boost w u) G (univ.erase u) 0 x * f x := by
    by_cases e : f x = 0
    · simp [e]
    rw [boost_valid w (good x e)]
    have h := remove_valid (good x e) G (univ.erase u) (by simp) 0
    rw [insert_erase (mem_univ u),zero_add] at h
    rw [h]
  simp_rw [eq,expand,mul_sum]
  rw [sum_comm]
  apply sum_eq_zero
  intro l _
  obtain ⟨Z,S,len,size,reads⟩ := seen l
  let v := if u ∈ hull w Z then u else w
  have hw := center_mem w Z
  have inside : v ∈ hull w Z := by unfold v; split <;> assumption
  refine disjoint_count (C := (hull w Z).erase v) u (by rw [len]; exact split)
    (g l) (preserved reads) ?_ ?_
  · intro y hy h
    have ne := (mem_erase.mp hy).1
    by_cases e : y = w
    · subst y
      simp only [if_true]
      intro hu
      exact h (mem_erase.mpr ⟨by simpa only [v,if_pos hu] using ne,hw⟩)
    rw [if_neg e]
    exact fun m => h (mem_erase.mpr ⟨by unfold v; split <;> assumption,m⟩)
  have le := card_hull w Z
  rw [len] at le
  refine lt_of_le_of_lt size (lt_of_lt_of_le cost (Nat.mul_le_mul_left a ?_))
  rw [card_erase_of_mem inside,num]
  omega

/-- Three views fixed by one key. -/
theorem grouped {I : Type} [Fintype I] (len : Z.length = 2)
    (split : SplitRows (a+2) G) (num : G.length = b+3) (cost : d < a*b)
    (g : I → Input t → ℤ) (f : Input t → ℤ)
    (seen : ∀ l, ∃ S, S.card ≤ d ∧ Sees w Z S (g l))
    (expand : ∀ x, f x = ∑ l, g l x)
    {u : Tag t} (good : ∀ x, f x ≠ 0 → Valid x u) :
    ∑ x, weight H G univ 1 x * f x = 0 := by
  refine grouped_general (w := w) split num cost g f ?_ expand good
  intro l
  obtain ⟨S,sz,reads⟩ := seen l
  exact ⟨Z,S,len,sz,reads⟩

#print axioms Joint.grouped_general
#print axioms Joint.grouped
end Joint
