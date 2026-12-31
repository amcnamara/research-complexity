import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.EquivFin
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Tactic.Ring

/- From a rectangular coefficient identity to simultaneous matrix queries.
   F is the input leg, G the output decoder, Z the coefficients of the
   address on the binary digit matrix. No boundedness of F or G is used. -/
namespace Bundle
open Finset
noncomputable section

variable {R J t H N : ℕ}

structure Tile (R J t H N : ℕ) where
  F : Fin N → Fin R → Fin J → ℝ
  G : Fin N → Fin J → ℝ
  Z : Fin N → Fin R → Fin t → ℤ
  mass : ∀ l, (∑ h, ∑ k, |Z l h k|) ≤ (H : ℤ)
  unit : ∀ h k i j e,
    (∑ l, G l e * F l i j * (Z l h k : ℝ)) =
      if h = i ∧ j = e then (2 : ℝ)^k.val else 0

abbrev Bits (R t : ℕ) := Fin R → Fin t → Fin 2

def value (x : Fin t → Fin 2) : ℝ :=
  ∑ k, (2 : ℝ)^k.val * (x k).val

def key (a : Tile R J t H N) (x : Bits R t) (l : Fin N) : ℤ :=
  ∑ h, ∑ k, a.Z l h k * ((x h k).val : ℤ)

theorem bounded (a : Tile R J t H N) (x : Bits R t) (l : Fin N) :
    |key a x l| ≤ (H : ℤ) := by
  refine le_trans ?_ (a.mass l)
  unfold key
  refine le_trans (abs_sum_le_sum_abs _ _) (sum_le_sum fun h _ => ?_)
  refine le_trans (abs_sum_le_sum_abs _ _) (sum_le_sum fun k _ => ?_)
  have hb : (x h k).val = 0 ∨ (x h k).val = 1 := by omega
  rcases hb with h0 | h1
  · simp [h0]
  · simp [h1]

theorem contract (a : Tile R J t H N) (x : Bits R t) (i : Fin R) (j e : Fin J) :
    (∑ l, a.G l e * a.F l i j * (key a x l : ℝ)) =
    if j = e then value (x i) else 0 := by
  calc
    _ = ∑ h, ∑ k, (∑ l, a.G l e * a.F l i j * (a.Z l h k : ℝ)) * (x h k).val := by
      simp only [key, Int.cast_sum, Int.cast_mul, Int.cast_natCast, mul_sum, sum_mul,
        ← mul_assoc]
      rw [sum_comm]
      exact sum_congr rfl fun _ _ => sum_comm
    _ = _ := by
      simp_rw [a.unit]
      by_cases hje : j = e
      · rw [sum_eq_single i]
        · simp [hje, value]
        · intro h _ hne
          simp [hne]
        · simp
      · simp [hje]

/-- Every unsigned value strictly below the endpoint has a t-bit expansion. -/
theorem expand (t n : ℕ) (hn : n < 2^t) :
    ∃ x : Fin t → Fin 2, value x = n := by
  induction t generalizing n with
  | zero =>
    have : n = 0 := by simpa using hn
    exact ⟨Fin.elim0, by simp [value, this]⟩
  | succ t ih =>
    rw [pow_succ'] at hn
    obtain ⟨x, hx⟩ := ih (n/2) (Nat.div_lt_of_lt_mul hn)
    refine ⟨Fin.cons (α := fun _ => Fin 2) ⟨n%2, by omega⟩ x, ?_⟩
    unfold value at hx ⊢
    rw [Fin.sum_univ_succ]
    simp only [Fin.cons_zero, Fin.cons_succ, Fin.val_zero, pow_zero, one_mul,
      Fin.val_succ, pow_succ', mul_assoc, ← mul_sum, hx]
    exact_mod_cast Nat.mod_add_div n 2

abbrev Slot (P Q N : ℕ) := Fin P × Fin Q × Fin N
abbrev Label (g H : ℕ) := Fin g → Fin (2*H+1)
abbrev Query (u : ℕ) := Fin u → Fin (u^4)

def pack (a : Tile R J t H N) (x : Bits R t) (l : Fin N) : Fin (2*H+1) :=
  ⟨(key a x l + H).toNat, by
    have := abs_le.mp (bounded a x l)
    omega⟩

def unpack (z : Fin (2*H+1)) : ℝ := ((z.val : ℤ) - H : ℤ)

theorem exactKey (a : Tile R J t H N) (x : Bits R t) (l : Fin N) :
    unpack (pack a x l) = key a x l := by
  have := abs_le.mp (bounded a x l)
  unfold unpack pack
  congr 1
  dsimp
  omega

variable {u P Q g : ℕ}

/-- One choice for each slot even on the last, incompletely occupied tile.
    A label has g components. Only its own slice contributes to a given input
    entry. All output weights in this statement are fixed before the query. -/
theorem assemble (a : Tile R J t H N) (width : u^4 ≤ 2^t)
    (row : Fin u ↪ Fin P × Fin g × Fin R) (col : Fin u ↪ Fin Q × Fin J) :
    ∃ (D : Slot P Q N → Label g H → Fin u → Fin u → ℝ)
      (pick : Query u → Slot P Q N → Label g H)
      (out : Slot P Q N → Fin u → ℝ),
    ∀ (w : Query u) (i j e : Fin u),
      (∑ l, out l e * D l (pick w l) i j) = if j = e then ((w i).val : ℝ) else 0 := by
  classical
  choose bit hb using fun n : Fin (u^4) => expand t n.val (n.isLt.trans_le width)
  let X (w : Query u) (p : Fin P) (r : Fin g) (i : Fin R) : Fin t → Fin 2 :=
    Function.extend row (fun h => bit (w h)) (fun _ _ => 0) (p,r,i)
  have hx (w : Query u) (i : Fin u) :
      value (X w (row i).1 (row i).2.1 (row i).2.2) = (w i).val := by
    simpa only [X, Prod.mk.eta, row.injective.extend_apply] using hb (w i)
  let D (l : Slot P Q N) (v : Label g H) (i j : Fin u) :=
    if l.1 = (row i).1 ∧ l.2.1 = (col j).1 then
      a.F l.2.2 (row i).2.2 (col j).2 * unpack (v (row i).2.1)
    else 0
  let pick (w : Query u) (l : Slot P Q N) (r : Fin g) := pack a (X w l.1 r) l.2.2
  let out (l : Slot P Q N) (e : Fin u) :=
    if l.2.1 = (col e).1 then a.G l.2.2 (col e).2 else 0
  refine ⟨D, pick, out, fun w i j e => ?_⟩
  rw [Fintype.sum_prod_type, sum_eq_single (row i).1]
  · rw [Fintype.sum_prod_type, sum_eq_single (col j).1]
    · by_cases h : (col j).1 = (col e).1
      · have iff : (col j).2 = (col e).2 ↔ j = e :=
          ⟨fun h' => col.injective (Prod.ext h h'), by rintro rfl; rfl⟩
        simp only [D, pick, out, h, and_self, if_true, exactKey, ← mul_assoc]
        simp only [contract, iff, hx]
      · have ne : j ≠ e := by rintro rfl; exact h rfl
        simp [out, h, ne]
    · intro q _ hq
      simp [D, hq]
    · simp
  · intro p _ hp
    simp [D, hp]
  · simp

/-- The common set is the graph of pick w, with distinct first projections.
    Even counting every label at every slot gives at most the cubic cap. -/
theorem readings (a : Tile R J t H N) (width : u^4 ≤ 2^t)
    (rows : u ≤ P * (g * R)) (cols : u ≤ Q * J)
    (space : (2*H+1)^g ≤ u) (cost : P * (Q * N) ≤ u^2) :
    Fintype.card (Slot P Q N × Label g H) ≤ u^3 ∧
    Fintype.card (Slot P Q N) = P * (Q * N) ∧
    ∃ (D : Slot P Q N → Label g H → Fin u → Fin u → ℝ)
      (pick : Query u → Slot P Q N → Label g H)
      (out : Slot P Q N → Fin u → ℝ),
    ∀ (w : Query u) (W : Fin u → Fin u → ℝ) (e : Fin u),
      (∑ l, out l e * (∑ i, ∑ j, D l (pick w l) i j * W i j)) =
      ∑ i, ((w i).val : ℝ) * W i e := by
  obtain ⟨row⟩ : Nonempty (Fin u ↪ Fin P × Fin g × Fin R) :=
    Function.Embedding.nonempty_of_card_le (by simpa using rows)
  obtain ⟨col⟩ : Nonempty (Fin u ↪ Fin Q × Fin J) :=
    Function.Embedding.nonempty_of_card_le (by simpa using cols)
  obtain ⟨D, pick, out, proof⟩ := assemble a width row col
  refine ⟨?_, by simp [Slot], D, pick, out, ?_⟩
  · simpa [Slot, Label, Fintype.card_fun, show u^3 = u^2*u by ring] using
      Nat.mul_le_mul cost space
  · intro w W e
    simp only [mul_sum, ← mul_assoc]
    rw [sum_comm]
    apply sum_congr rfl
    intro i _
    rw [sum_comm]
    simp [← sum_mul, proof]

#print axioms bounded
#print axioms contract
#print axioms expand
#print axioms assemble
#print axioms readings

end
end Bundle
