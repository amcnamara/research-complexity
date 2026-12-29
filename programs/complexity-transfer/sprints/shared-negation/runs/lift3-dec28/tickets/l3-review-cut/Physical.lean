import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Fintype.BigOperators

/-! Overlapping observations can order a list, but we count only the distinct
physical words on the union of their NOTs and on the remaining NOTs. -/
namespace JointCut
open Finset

variable {G W : Type*} [Fintype G] {u t : ℕ}
abbrev Front (u : ℕ) := Fin u → Bool

/-- A link orders every observed group word. When all group words agree,
the remaining transcript cannot go down. A falling output then forces a rise. -/
def Link (p : Front u → G → ℕ) (a : W → Front u) (b : W → Fin (2^t))
    (out : W → Bool) (x y : W) : Prop :=
  (∀ j, p (a x) j ≤ p (a y) j) ∧
  (p (a x) = p (a y) →
    b x ≤ b y ∧ (out x = true → out y = false → b x < b y))

def key (p : Front u → G → ℕ) (a : W → Front u) (b : W → Fin (2^t)) (x : W) : ℕ :=
  (∑ j, p (a x) j) * 2^t + (b x).val

theorem ordered {p : Front u → G → ℕ} {a : W → Front u} {b : W → Fin (2^t)}
    {out : W → Bool} {x y : W} (h : Link p a b out x y) :
    key p a b x ≤ key p a b y ∧
      (out x = true → out y = false → key p a b x < key p a b y) := by
  unfold key
  by_cases eq : p (a x) = p (a y)
  · rw [eq]
    obtain ⟨weak, strict⟩ := h.2 eq
    exact ⟨Nat.add_le_add_left weak _, fun hi lo => Nat.add_lt_add_left (strict hi lo) _⟩
  · obtain ⟨i,ne⟩ := not_forall.mp (show ¬∀ i, p (a x) i = p (a y) i from
      fun e => eq (funext e))
    have gap : (∑ j, p (a x) j) < ∑ j, p (a y) j :=
      sum_lt_sum (fun j _ => h.1 j) ⟨i, mem_univ _, lt_of_le_of_ne (h.1 i) ne⟩
    have big := Nat.mul_le_mul_right (2^t) (Nat.succ_le_of_lt gap)
    rw [Nat.succ_mul] at big
    have bound := (b x).isLt
    constructor
    · omega
    · intros
      omega

/-- x n may be the final y. There are n falling links, with a weak
link to the next x after each one. No disjointness of the groups is used. -/
theorem physical (p : Front u → G → ℕ) (a : W → Front u) (b : W → Fin (2^t))
    (out : W → Bool) (x y : ℕ → W) (n : ℕ)
    (down : ∀ i < n, Link p a b out (x i) (y i) ∧ out (x i) = true ∧ out (y i) = false)
    (bridge : ∀ i < n, Link p a b out (y i) (x (i+1))) :
    n + 1 ≤ 2^(u+t) := by
  let f : Fin (n+1) → ℕ := fun i => key p a b (x i)
  have strict : StrictMono f := by
    apply Fin.strictMono_iff_lt_succ.mpr
    intro i
    obtain ⟨h,hi,lo⟩ := down i i.isLt
    exact lt_of_lt_of_le ((ordered h).2 hi lo) (ordered (bridge i i.isLt)).1
  let word : Fin (n+1) → Front u × Fin (2^t) := fun i => (a (x i), b (x i))
  have inj : Function.Injective word := by
    intro i j e
    obtain ⟨ha,hb⟩ := Prod.mk.inj e
    apply strict.injective
    simp only [f, key, ha, hb]
  have h := Fintype.card_le_of_injective word inj
  simpa [Front, Fintype.card_fun, pow_add] using h

#print axioms ordered
#print axioms physical
end JointCut
