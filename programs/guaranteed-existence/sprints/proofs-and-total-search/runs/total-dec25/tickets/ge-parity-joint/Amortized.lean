import Hull

/-! Pay once for the union of queried rows of each term. Only the
intersection with a processed group is charged at that step. -/
namespace Joint
open Residual Pointers Extra GroupsBound Finset
open scoped Classical
variable {t a b d : ℕ} {G : List (Group t)} {S : Group t}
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

theorem disjoint_count (len : Z.length = 2) (split : SplitRows (a+2) G)
    (g : Input t → ℤ) (keep : Preserved w Z G S g)
    (out : ∀ u ∈ U, u ∉ C → u ∉ hull w Z)
    (cost : S.card < a * (G.length - C.card)) :
    ∑ x, weight H G U 0 x * g x = 0 := by
  induction G generalizing g U C S with
  | nil => simp at cost
  | cons A G ih =>
    obtain ⟨size,disj,tail⟩ := split
    rw [List.length_cons] at cost
    simp only [weight,zero_mul,sub_zero,sum_mul]
    rw [sum_comm]
    apply sum_eq_zero
    intro u hu
    have next : Preserved w Z G (S \ A) (fun x => H A u x * g x) := by
      intro B hB i hi unused y hy hw hz x
      have free : i ∉ A := fun h => disjoint_left.mp (disj B hB) h hi
      have old : i ∉ S := fun h => unused (mem_sdiff.mpr ⟨h,free⟩)
      simp only [local_H A u i y hy free,keep B (List.mem_cons_of_mem _ hB) i hi old y hy hw hz]
    have smaller : ∀ v ∈ U.erase u, v ∉ C.erase u → v ∉ hull w Z := by
      intro v hv h
      obtain ⟨ne,mem⟩ := mem_erase.mp hv
      exact out v mem (fun e => h (mem_erase.mpr ⟨ne,e⟩))
    by_cases pay : (S \ A).card < a * (G.length - (C.erase u).card)
    · simp_rw [mul_comm (H A u _) (weight H G _ _ _),mul_assoc]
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
    obtain ⟨T,ht,make⟩ := outside_free (out u hu no)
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
    simp_rw [mul_assoc]
    apply cancel A i hi u
    intro c
    obtain ⟨y,hy,hit,hw,hz⟩ := make i ok c
    refine ⟨y,hy,hit,?_⟩
    intro x
    rw [keep A (by simp) i hi free y hy hw hz,
      local_weight local_H G _ _ i y hy (fun B hb => disjoint_left.mp (disj B hb) hi)]

/-- The support hypothesis applies to the sum. Every summand can
charge a different set of rows. -/
theorem grouped {I : Type} [Fintype I] (len : Z.length = 2)
    (split : SplitRows (a+2) G) (num : G.length = b+3) (cost : d < a*b)
    (g : I → Input t → ℤ) (f : Input t → ℤ)
    (seen : ∀ l, ∃ S, S.card ≤ d ∧ Sees w Z S (g l))
    (expand : ∀ x, f x = ∑ l, g l x)
    {u : Tag t} (inside : u ∈ hull w Z) (good : ∀ x, f x ≠ 0 → Valid x u) :
    ∑ x, weight H G univ 1 x * f x = 0 := by
  have eq (x : Input t) : weight H G univ 1 x * f x =
      weight H G (univ.erase u) 0 x * f x := by
    by_cases e : f x = 0
    · simp [e]
    have h := remove_valid (good x e) G (univ.erase u) (by simp) 0
    rw [insert_erase (mem_univ u),zero_add] at h
    rw [h]
  simp_rw [eq,expand,mul_sum]
  rw [sum_comm]
  apply sum_eq_zero
  intro l _
  obtain ⟨S,size,reads⟩ := seen l
  refine disjoint_count (C := (hull w Z).erase u) len split (g l) (preserved reads) ?_ ?_
  · intro y hy h e
    exact h (mem_erase.mpr ⟨(mem_erase.mp hy).1,e⟩)
  have le : (hull w Z).card ≤ 4 := by simpa [len] using card_hull w Z
  refine lt_of_le_of_lt size (lt_of_lt_of_le cost (Nat.mul_le_mul_left a ?_))
  rw [card_erase_of_mem inside,num]
  omega

#print axioms Joint.grouped
end Joint
