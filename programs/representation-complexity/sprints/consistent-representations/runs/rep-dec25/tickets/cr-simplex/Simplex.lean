import PairCut

/-! The single-bit comparison (3), product inequality (4), and pairing
step of simplex.md using the row lemma from cr-pairing/PairCut.lean. -/
namespace SimplexLists
open Finset PairCut
noncomputable section

variable {X Y G : Type*} [DecidableEq G]

/-- Clip one label, pay in full on other labels with the same bit,
and ignore the other half of the alphabet. -/
def score (I : Finset X) (a : X → G) (f : X → ℝ) (bit : G → Bool) (c : G) (t : ℝ) : ℝ :=
  ∑ i ∈ I, if bit (a i) = bit c then pay c (a i) (f i) t else 0

def Within (I : Finset X) (a : X → G) (f : X → ℝ) (bit : G → Bool) (R : ℝ) : Prop :=
  ∀ (c : G) (t : ℝ), 0 ≤ t → score I a f bit c t ≤ R*t

/-- Relabeling can interchange the two classes. -/
theorem relabel {I : Finset X} {a : X → G} {f : X → ℝ}
    {bit : G → Bool} {R : ℝ} (bound : Within I a f bit R)
    (e : G ≃ G) (same : ∀ u v, bit (e u) = bit (e v) ↔ bit u = bit v) :
    Within I (fun i => e (a i)) f bit R := by
  intro c t ht
  obtain ⟨u, rfl⟩ := e.surjective c
  simpa only [score, same, pay, e.apply_eq_iff_eq] using bound u t ht

/-- The other class never enters the restricted single-label estimate. -/
theorem restrict {I : Finset X} {a : X → G} {f : X → ℝ}
    {bit : G → Bool} {R : ℝ} (hf : ∀ i ∈ I, 0 ≤ f i) (hr : 0 ≤ R)
    (bound : Within I a f bit R) (u : Bool) :
    Capped (I.filter fun i => bit (a i) = u) a f R := by
  intro c t ht
  by_cases hu : bit c = u
  · simpa only [score, hu, sum_filter] using bound c t ht
  apply le_trans _ (mul_nonneg hr ht)
  apply sum_nonpos
  intro i hi
  obtain ⟨hi, hb⟩ := mem_filter.mp hi
  have ne : a i ≠ c := fun he => hu (he ▸ hb)
  rw [pay, if_neg ne]
  exact neg_nonpos.mpr (hf i hi)

/-- Equation (4). The right labels have already been translated so
equality of the two labels means the target combined cell. -/
theorem product [Nonempty G] {I : Finset X} {J : Finset Y}
    {a : X → G} {b : Y → G} {f : X → ℝ} {g : Y → ℝ}
    {R V t : ℝ} {bit : G → Bool}
    (hf : ∀ i ∈ I, 0 ≤ f i) (hg : ∀ j ∈ J, 0 ≤ g j)
    (hr : 0 ≤ R) (hv : 0 ≤ V) (ht : 0 ≤ t)
    (h : Within I a f bit R) (k : Within J b g bit V) :
    (∑ i ∈ I, ∑ j ∈ J, if bit (a i) = bit (b j) then
      pay (a i) (b j) (f i*g j) t else 0) ≤ 2*R*V*t := by
  let part := fun (u : Bool) (i : X) (j : Y) =>
    if bit (a i) = u ∧ bit (b j) = u then pay (a i) (b j) (f i*g j) t else 0
  have one (u : Bool) : (∑ i ∈ I, ∑ j ∈ J, part u i j) ≤ R*V*t := by
    have aux := matched (fun i hi => hf i (mem_filter.mp hi).1)
      (fun j hj => hg j (mem_filter.mp hj).1) hr hv ht
      (restrict hf hr h u) (restrict hg hv k u)
    simp only [sum_filter] at aux
    apply le_trans (le_of_eq _) aux
    apply sum_congr rfl
    intro i _
    by_cases hi : bit (a i) = u <;> simp [part, hi]
  have split (i : X) (j : Y) :
      (if bit (a i) = bit (b j) then pay (a i) (b j) (f i*g j) t else 0) =
      part false i j + part true i j := by
    unfold part
    cases bit (a i) <;> cases bit (b j) <;> simp
  simp_rw [split, sum_add_distrib]
  linarith [one true, one false]

/-- Square a positive comparison. Assume the enumeration of all words
with a specified full label. The bit restriction introduces no further
multiplicity or conditioning loss. -/
theorem paired (I : Finset X) (D : Finset Y) (flip : X → Y → X)
    (a : X → G) (f : X → ℝ) (bit : G → Bool) (c : G) (t : ℝ)
    (hf : ∀ i, 0 ≤ f i) (ht : 0 ≤ t) (hpos : 0 ≤ score I a f bit c t)
    (enum : ∀ x ∈ I, ∀ F : X → ℝ,
      (∑ d ∈ D, F (flip x d)) = ∑ y ∈ I, if a y = a x then F y else 0) :
    (score I a f bit c t)^2 ≤
      ∑ d ∈ D, score I a (fun i => f i * f (flip i d)) bit c (t^2) := by
  let J := I.filter fun i => bit (a i) = bit c
  have enum' : ∀ x ∈ J, ∀ F : X → ℝ,
      (∑ d ∈ D, F (flip x d)) = ∑ y ∈ J, if a y = a x then F y else 0 := by
    intro x hx F
    obtain ⟨hi, hb⟩ := mem_filter.mp hx
    rw [enum x hi F]
    unfold J
    rw [sum_filter]
    apply sum_congr rfl
    intro y _
    by_cases hy : a y = a x <;> simp [hy, hb]
  have signed (w : X → ℝ) (u : ℝ) :
      score I a w bit c u = ∑ i ∈ J, pay c (a i) (w i) u := by
    unfold J
    rw [sum_filter]
    rfl
  have split : score I a f bit c t =
      (∑ i ∈ J, hits a f c t i) - ∑ i ∈ J, misses a f c i := by
    rw [signed, ← sum_sub_distrib]
    apply sum_congr rfl
    intro i _
    by_cases h : a i = c <;> simp [pay, hits, misses, h]
  have hb : 0 ≤ ∑ i ∈ J, misses a f c i := by
    apply sum_nonneg
    intro i _
    unfold misses
    split <;> simp [hf]
  calc
    _ ≤ (∑ i ∈ J, hits a f c t i)^2 - (∑ i ∈ J, misses a f c i)^2 := by
      rw [split] at hpos ⊢
      nlinarith [mul_nonneg hb hpos]
    _ ≤ ∑ d ∈ D, ∑ i ∈ J, pair a f c t i (flip i d) :=
        ordered J D flip a f c t hf enum'
    _ ≤ _ := by
      apply sum_le_sum
      intro d _
      rw [signed]
      exact sum_le_sum fun i _ => clipped_pair a f c t hf ht i (flip i d)

/-- The incidence table in simplex.md charges each off-support mass
three times. The four inequalities hold on the same weighted list. -/
theorem fourTests (v0 v1 v2 v4 p3 p5 p6 p7 e C : ℝ)
    (h0 : v0 - (p3+p5+p6) ≤ C) (h1 : v1 - (p3+p5+p7) ≤ C)
    (h2 : v2 - (p3+p6+p7) ≤ C) (h4 : v4 - (p5+p6+p7) ≤ C)
    (inside : 1-e ≤ v0+v1+v2+v4) (outside : p3+p5+p6+p7 ≤ e) :
    1-4*e ≤ 4*C := by
  linarith

#print axioms relabel
#print axioms restrict
#print axioms product
#print axioms paired
#print axioms fourTests
end
end SimplexLists
