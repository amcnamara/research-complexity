import Mathlib.Combinatorics.SimpleGraph.DegreeSum
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Zify

namespace TerminalLines
open SimpleGraph Finset
variable {V : Type} [Fintype V] [Nonempty V] [DecidableEq V]
variable (G : SimpleGraph V) [DecidableRel G.Adj]

-- G consists of pairs NOT marked by any charged line.
-- If a triangle survived, its three unsplit vertices would have two colours.
def Obstruction : Prop :=
  ∀ x y z, G.Adj x y → G.Adj y z → G.Adj x z →
    ∃ a b c : Bool, a ≠ b ∧ b ≠ c ∧ a ≠ c

theorem complement_bound (h : Obstruction G) :
    4 * G.edgeFinset.card ≤ (Fintype.card V)^2 := by
  obtain ⟨v, _, hv⟩ := (univ : Finset V).exists_max_image (fun v => G.degree v) univ_nonempty
  let S := G.neighborFinset v
  have hs : S.card = G.degree v := G.card_neighborFinset_eq_degree v
  have hi (x) (hx : x ∈ S) : G.degree x ≤ Sᶜ.card := by
    rw [← G.card_neighborFinset_eq_degree]
    apply card_le_card
    intro y hy
    apply mem_compl.mpr
    intro hxy
    obtain ⟨a, b, c, hab, hbc, hac⟩ := h v x y
      ((G.mem_neighborFinset v x).mp hx) ((G.mem_neighborFinset x y).mp hy)
      ((G.mem_neighborFinset v y).mp hxy)
    cases a <;> cases b <;> cases c <;> contradiction
  have ht : 2 * G.edgeFinset.card ≤ S.card * Sᶜ.card + Sᶜ.card * S.card := by
    rw [← G.sum_degrees_eq_twice_card_edges, ← sum_add_sum_compl S]
    have h₁ := sum_le_sum (s := S) (f := fun v => G.degree v) (g := fun _ => Sᶜ.card) hi
    have h₂ := sum_le_sum (s := Sᶜ) (f := fun v => G.degree v) (g := fun _ => S.card)
      (fun x _ => by rw [hs]; exact hv x (mem_univ x))
    simpa only [sum_const, smul_eq_mul] using Nat.add_le_add h₁ h₂
  have he : Sᶜ.card + S.card = Fintype.card V := by
    rw [card_compl, Nat.sub_add_cancel (card_le_univ S)]
  rw [← he]
  zify at ht ⊢
  nlinarith [sq_nonneg ((S.card : ℤ) - (Sᶜ.card : ℤ))]

theorem line_bound (h : Obstruction G) (lines N : ℕ)
    (size : Fintype.card V = 2*N)
    (account : N*(2*N-1) ≤ G.edgeFinset.card + lines) :
    N*(N-1) ≤ lines := by
  have hb := complement_bound G h
  rw [size] at hb
  cases N with
  | zero => simp
  | succ n =>
    rw [show 2*(n+1)-1 = 2*n+1 by omega] at account
    rw [Nat.add_sub_cancel]
    nlinarith

-- Two independent toggles in the sharpness example.
theorem opposite (part part' parity parity' : Bool)
    (flip : (part = part' ∧ parity ≠ parity') ∨ (part ≠ part' ∧ parity = parity')) :
    xor part parity ≠ xor part' parity' := by
  cases part <;> cases part' <;> cases parity <;> cases parity' <;> simp_all

#print axioms complement_bound
#print axioms line_bound
#print axioms opposite
end TerminalLines
