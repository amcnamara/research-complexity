import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- Independent finite checks for the subset-threshold comparison.
   The row structure is conditional on the assignment of every support
   to a row. The moment check uses a conditional hit bound; it makes
   no independence assumption between the witness and original row. -/
namespace SubsetReview

section Rows
variable {X I : Type}

/-- Delete a nonempty set of private points per row, allowing any
    number on unused rows. Every row is disabled by the same word.
    The R-pins survive and each chosen witness loses just its own holes. -/
theorem privateDeletion
    (R U : Set X) (row : I → Set X → Prop) (W holes : I → Set X)
    (pins : R ⊆ U)
    (minimal : ∀ x ∈ U, x ∉ R →
      ¬ ∀ i, ∃ S, row i S ∧ S ⊆ U ∧ x ∉ S)
    (win : ∀ i, row i (W i)) (inside : ∀ i, W i ⊆ U)
    (nonempty : ∀ i, (holes i).Nonempty)
    (privatePt : ∀ i, holes i ⊆ W i)
    (outside : ∀ i x, x ∈ holes i → x ∉ R)
    (unique : ∀ i j, i ≠ j → ∀ x ∈ holes i, x ∉ W j) :
    ∃ N : Set X, R ⊆ N ∧ N ⊆ U ∧
      (∀ i S, row i S → ¬ S ⊆ N) ∧ (∀ i, W i \ N = holes i) := by
  let N := {x ∈ U | ∀ i, x ∉ holes i}
  have sub : N ⊆ U := fun _ hx => hx.1
  refine ⟨N, ?_, sub, ?_, ?_⟩
  · exact fun x hx => ⟨pins hx, fun i hi => outside i x hi hx⟩
  · intro i S hs hin
    obtain ⟨x, hx⟩ := nonempty i
    apply minimal x (inside i (privatePt i hx)) (outside i x hx)
    intro j
    by_cases he : i = j
    · subst j
      exact ⟨S, hs, Set.Subset.trans hin sub, fun h => (hin h).2 i hx⟩
    exact ⟨W j, win j, inside j, unique i j he x hx⟩
  · intro i
    apply Set.ext
    intro x
    constructor
    · intro hx
      by_contra hout
      apply hx.2
      refine ⟨inside i hx.1, ?_⟩
      intro j hj
      by_cases he : j = i
      · subst j
        exact hout hj
      exact unique j i he x hj hx.1
    · exact fun hx => ⟨privatePt i hx, fun hn => hn.2 i hx⟩

end Rows

section Moments

lemma point (T z e : ℝ) (hT : 0 ≤ T) (hz : 0 ≤ z) (he : 0 ≤ e) (top : e ≤ 1) :
    T^3 * (e * z) ≤ T^4 * e + z^4 := by
  rcases le_total z T with h | h
  · calc
      _ ≤ T^3 * (e * T) := mul_le_mul_of_nonneg_left
        (mul_le_mul_of_nonneg_left h he) (pow_nonneg hT 3)
      _ = T^4 * e := by ring
      _ ≤ _ := le_add_of_nonneg_right (pow_nonneg hz 4)
  · calc
      _ ≤ z^3 * (1 * z) := mul_le_mul (pow_le_pow_left₀ hT h 3)
        (mul_le_mul_of_nonneg_right top hz) (mul_nonneg he hz) (pow_nonneg hz 3)
      _ = z^4 := by ring
      _ ≤ _ := le_add_of_nonneg_left (mul_nonneg (pow_nonneg hT 4) he)

variable {Ω S : Type} [Fintype Ω] [Fintype S]
def avg (p f : Ω → ℝ) := ∑ x, p x * f x

lemma oneSlot (p z e : Ω → ℝ) (T δ C : ℝ)
    (hp : ∀ x, 0 ≤ p x) (hT : 0 ≤ T)
    (hz : ∀ x, 0 ≤ z x) (he : ∀ x, 0 ≤ e x ∧ e x ≤ 1)
    (few : avg p e ≤ δ) (fourth : avg p (fun x => z x ^ 4) ≤ C) :
    T^3 * avg p (fun x => e x * z x) ≤ T^4 * δ + C := by
  calc
    _ ≤ T^4 * avg p e + avg p (fun x => z x ^ 4) := by
      unfold avg
      rw [Finset.mul_sum, Finset.mul_sum, ← Finset.sum_add_distrib]
      apply Finset.sum_le_sum
      intro x _
      have b := point T (z x) (e x) hT (hz x) (he x).1 (he x).2
      calc
        _ = p x * (T^3 * (e x * z x)) := by ring
        _ ≤ p x * (T^4 * e x + z x^4) := mul_le_mul_of_nonneg_left b (hp x)
        _ = _ := by ring
    _ ≤ _ := add_le_add (mul_le_mul_of_nonneg_left few (pow_nonneg hT 4)) fourth

/-- For one observer and one row let q count unwired coordinates.
    The conditional list union bound is 'hit', with b = four times
    the list length. Only the original row needs a fourth moment. -/
theorem cancelSlots (p bad : Ω → ℝ) (z e : S → Ω → ℝ)
    (T δ C b q : ℝ) (hp : ∀ x, 0 ≤ p x)
    (hT : 0 ≤ T) (hδ : 0 ≤ δ) (hC : 0 ≤ C) (hb : 0 ≤ b) (hq : 0 < q)
    (slots : (Fintype.card S : ℝ) ≤ q)
    (hz : ∀ i x, 0 ≤ z i x) (he : ∀ i x, 0 ≤ e i x ∧ e i x ≤ 1)
    (few : ∀ i, avg p (e i) ≤ δ) (fourth : ∀ i, avg p (fun x => z i x ^ 4) ≤ C)
    (hit : ∀ x, q * bad x ≤ b * ∑ i, e i x * z i x) :
    T^3 * avg p bad ≤ b * (T^4 * δ + C) := by
  have total : q * avg p bad ≤ b * ∑ i, avg p (fun x => e i x * z i x) := by
    unfold avg
    rw [Finset.mul_sum, Finset.sum_comm (s := Finset.univ (α := S)), Finset.mul_sum]
    apply Finset.sum_le_sum
    intro x _
    calc
      _ = p x * (q * bad x) := by ring
      _ ≤ p x * (b * ∑ i, e i x * z i x) := mul_le_mul_of_nonneg_left (hit x) (hp x)
      _ = _ := by rw [← Finset.mul_sum]; ring
  apply le_of_mul_le_mul_left _ hq
  calc
    _ = T^3 * (q * avg p bad) := by ring
    _ ≤ T^3 * (b * ∑ i, avg p (fun x => e i x * z i x)) :=
      mul_le_mul_of_nonneg_left total (pow_nonneg hT 3)
    _ = b * ∑ i, T^3 * avg p (fun x => e i x * z i x) := by
      rw [← Finset.mul_sum]; ring
    _ ≤ b * ∑ _i : S, (T^4 * δ + C) :=
      mul_le_mul_of_nonneg_left (Finset.sum_le_sum fun i _ =>
        oneSlot p (z i) (e i) T δ C hp hT (hz i) (he i) (few i) (fourth i)) hb
    _ = b * ((Fintype.card S : ℝ) * (T^4 * δ + C)) := by simp
    _ ≤ b * (q * (T^4 * δ + C)) := mul_le_mul_of_nonneg_left
      (mul_le_mul_of_nonneg_right slots
        (add_nonneg (mul_nonneg (pow_nonneg hT 4) hδ) hC)) hb
    _ = _ := by ring

end Moments

#print axioms privateDeletion
#print axioms oneSlot
#print axioms cancelSlots
end SubsetReview
