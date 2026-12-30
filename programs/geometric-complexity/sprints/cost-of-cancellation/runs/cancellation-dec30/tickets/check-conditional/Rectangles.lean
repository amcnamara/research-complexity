import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fin.Tuple.Basic
import Mathlib.Data.Finset.Union
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/- Disjoint pairs as words in {unused, left, right}. The validity
   condition is Kaibel and Weltge, arXiv:1307.3543v6, equation (1).
   Here we count using overlapping unions of suffixes. -/
namespace ConditionalRectangles
open Finset
variable {m : ℕ}
abbrev Word (m : ℕ) := Fin m → Fin 3

def hit (x y : Word m) : ℕ := ∑ i, if x i = 1 ∧ y i = 2 then 1 else 0

def Valid (s : Finset (Word m)) := ∀ x ∈ s, ∀ y ∈ s, hit x y ≠ 1

private theorem suffix (a b : Fin 3) (x y : Word m) :
    hit (m := m+1) (Fin.cons a x) (Fin.cons b y) =
      (if a = 1 ∧ b = 2 then 1 else 0) + hit x y := by
  unfold hit
  rw [Fin.sum_univ_succ]
  simp only [Fin.cons_zero, Fin.cons_succ]

private theorem same (x : Word m) : hit x x = 0 := by
  apply sum_eq_zero
  intro i _
  split
  · next h => exact False.elim ((by decide : (1 : Fin 3) ≠ 2) (h.1.symm.trans h.2))
  · rfl

theorem valid_size (s : Finset (Word m)) (valid : Valid s) : s.card ≤ 2^m := by
  classical
  induction m with
  | zero => simpa [Word] using s.card_le_univ
  | succ m ih =>
    let pack (a : Fin 3) (x : Word m) : Word (m+1) := Fin.cons a x
    let S (a : Fin 3) := univ.filter fun x => pack a x ∈ s
    have get (a) (x) (h : x ∈ S a) : pack a x ∈ s := (mem_filter.mp h).2
    have total : s.card ≤ (S 0).card + (S 1).card + (S 2).card := by
      calc
        _ ≤ #(univ.biUnion fun a => (S a).image (pack a)) := by
          apply card_le_card
          intro x hx
          have eq : pack (x 0) (Fin.tail x) = x := Fin.cons_self_tail x
          exact mem_biUnion.mpr ⟨x 0, mem_univ _, mem_image.mpr
            ⟨Fin.tail x, mem_filter.mpr ⟨mem_univ _, eq.symm ▸ hx⟩, eq⟩⟩
        _ ≤ ∑ a, #((S a).image (pack a)) := card_biUnion_le
        _ ≤ ∑ a, #(S a) := sum_le_sum fun _ _ => card_image_le
        _ = _ := Fin.sum_univ_three _
    have good (a : Fin 3) : Valid (S 0 ∪ S a) := by
      intro x hx y hy
      have chooseSide (z : Word m) (h : z ∈ S 0 ∪ S a) :
          ∃ b, (b = 0 ∨ b = a) ∧ pack b z ∈ s := by
        rcases mem_union.mp h with h0 | ha
        · exact ⟨0, Or.inl rfl, get 0 z h0⟩
        · exact ⟨a, Or.inr rfl, get a z ha⟩
      obtain ⟨b, hb, ub⟩ := chooseSide x hx
      obtain ⟨c, hc, uc⟩ := chooseSide y hy
      have none : ¬ (b = 1 ∧ c = 2) := by
        rintro ⟨e, f⟩
        rcases hb with hb | hb <;> rcases hc with hc | hc <;> omega
      have no := valid _ ub _ uc
      unfold pack at no
      rwa [suffix, if_neg none, zero_add] at no
    have dis : Disjoint (S 0 ∩ S 1) (S 0 ∩ S 2) := by
      apply disjoint_left.mpr
      intro x hx hy
      have h := valid _ (get 1 x (mem_inter.mp hx).2) _ (get 2 x (mem_inter.mp hy).2)
      unfold pack at h
      rw [suffix, same, if_pos ⟨rfl, rfl⟩, add_zero] at h
      exact h rfl
    have overlap := card_le_card (show (S 0 ∩ S 1) ∪ (S 0 ∩ S 2) ⊆ S 0 from
      union_subset inter_subset_left inter_subset_left)
    rw [card_union_of_disjoint dis] at overlap
    have a := card_union_add_card_inter (S 0) (S 1)
    have b := card_union_add_card_inter (S 0) (S 2)
    have l := ih _ (good 1)
    have r := ih _ (good 2)
    rw [pow_succ]
    omega

def Used (x : Word m) : Prop := ∃ i, x i = 1

/-- The diagonal ranges over disjoint pairs. The rows indexed by an
empty left set have no assumed support value. A separate class pays for
all those pairs. Row and column factors need only give nonnegative terms. -/
theorem perturbed_cover {b : ℕ} (pos : 0 < b)
    (a z : Fin b → Word m → ℝ) (τ low high : ℝ)
    (tpos : 0 ≤ τ) (tbound : (b : ℝ) * τ ≤ 1)
    (gap : low * high < τ * τ)
    (nonneg : ∀ i x y, 0 ≤ a i x * z i y)
    (diag : ∀ x, Used x → 1 ≤ ∑ i, a i x * z i x)
    (small : ∀ x y, Used x → hit x y = 1 → ∑ i, a i x * z i y ≤ low)
    (cap : ∀ x y, Used x → ∑ i, a i x * z i y ≤ high) :
    3^m ≤ (b+1)*2^m := by
  classical
  let S (i : Fin b) := univ.filter (fun x => Used x ∧ τ ≤ a i x * z i x)
  let emptyLeft := (univ : Finset (Word m)).filter (fun x => ¬Used x)
  have emptyOK : Valid emptyLeft := by
    intro x hx y _
    have hn := (mem_filter.mp hx).2
    have zero : hit x y = 0 := by
      apply sum_eq_zero
      intro j _
      exact if_neg fun h => hn ⟨j, h.1⟩
    omega
  have valid (i) : Valid (S i) := by
    intro x hx y hy one
    obtain ⟨ux, bx⟩ := (mem_filter.mp hx).2
    obtain ⟨uy, by'⟩ := (mem_filter.mp hy).2
    have term (v w : Word m) : a i v * z i w ≤ ∑ j, a j v * z j w :=
      single_le_sum (f := fun j => a j v * z j w)
        (fun j _ => nonneg j v w) (mem_univ i)
    have tiny := (term x y).trans (small x y ux one)
    have big := (term y x).trans (cap y x uy)
    have bad : τ * τ ≤ low * high := by
      calc
        _ ≤ (a i x * z i x) * (a i y * z i y) := mul_le_mul bx by' tpos (nonneg i x x)
        _ = (a i x * z i y) * (a i y * z i x) := by ring
        _ ≤ _ := mul_le_mul tiny big (nonneg i y x) ((nonneg i x y).trans tiny)
    exact not_le_of_gt gap bad
  have cover : (univ : Finset (Word m)) ⊆ emptyLeft ∪ univ.biUnion S := by
    intro x hx
    by_cases u : Used x
    · refine mem_union.mpr (.inr (mem_biUnion.mpr ?_))
      have heavy : ∃ i, τ ≤ a i x * z i x := by
        apply Classical.byContradiction
        intro no
        have ne : (univ : Finset (Fin b)).Nonempty := ⟨⟨0, pos⟩, mem_univ _⟩
        have lt : ∑ i, a i x * z i x < ∑ _i : Fin b, τ :=
          sum_lt_sum_of_nonempty ne fun i _ => lt_of_not_ge fun h => no ⟨i, h⟩
        simp only [sum_const, card_fin, nsmul_eq_mul] at lt
        exact not_lt_of_ge (tbound.trans (diag x u)) lt
      obtain ⟨i, high'⟩ := heavy
      exact ⟨i, mem_univ _, mem_filter.mpr ⟨hx, u, high'⟩⟩
    · exact mem_union.mpr (.inl (mem_filter.mpr ⟨hx, u⟩))
  calc
    3^m = #(univ : Finset (Word m)) := by simp [Word]
    _ ≤ _ := card_le_card cover
    _ ≤ emptyLeft.card + #(univ.biUnion S) := card_union_le _ _
    _ ≤ 2^m + ∑ _i : Fin b, 2^m :=
      Nat.add_le_add (valid_size _ emptyOK) (card_biUnion_le.trans
        (sum_le_sum fun i _ => valid_size _ (valid i)))
    _ = (b+1)*2^m := by simp [add_mul, add_comm]

/-- Specialize low to m² times the coordinate width and high to m²+1. -/
theorem threshold (b m : ℝ) (hb : 0 < b) (hm : 1 ≤ m) :
    (m^2 * (1 / (4*b^2*m^4))) * (m^2+1) < (1/b)*(1/b) := by
  have mp : 0 < m := lt_of_lt_of_le zero_lt_one hm
  have m2 : 1 ≤ m^2 := by nlinarith
  rw [← mul_div_assoc, mul_one, div_mul_eq_mul_div, div_mul_div_comm, one_mul]
  apply (div_lt_div_iff₀ (by positivity) (by positivity)).mpr
  have hh := mul_lt_mul_of_pos_left
    (show m^2+1 < 4*m^2 by linarith) (show 0 < b^2*m^2 by positivity)
  linarith only [hh]

#print axioms threshold
#print axioms valid_size
#print axioms perturbed_cover
end ConditionalRectangles
