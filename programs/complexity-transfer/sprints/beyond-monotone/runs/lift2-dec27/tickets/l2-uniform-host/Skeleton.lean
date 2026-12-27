import Mathlib.Algebra.Order.Field.Rat
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Local obligations for a single graph at all budgets. None of the inputs
    assumes a relation between packings at different scales. -/
namespace UniformHost

/-- Two retained coordinates suffice for reachability on the entire ambient
tuple set, including tuples whose deleted coordinates are never selected.
Here R is reachability in the induced piece. -/
theorem tuple_bridge {I Q : Type} (i j : I) (h : i ≠ j)
    (R : (I → Q) → (I → Q) → Prop)
    (trans : ∀ a b c, R a b → R b c → R a c)
    (left : ∀ a b, a i = b i → R a b)
    (right : ∀ a b, a j = b j → R a b)
    (x y : I → Q) : R x y := by
  classical
  let z := fun k => if k = i then x k else y k
  exact trans x z y (left x z (by simp [z])) (right z y (by simp [z, Ne.symm h]))

/-- Every cut of the cycle replacement. Here J bounds cycle lengths, d
counts crossing edges, p counts split cycles, a is the smaller rounded
count of cycles and w the smaller unrounded count of sockets. -/
theorem round_cut (h J D d p a w : ℚ) (hp : 0 ≤ h) (hJ : 0 ≤ J)
    (hD : 0 ≤ D) (splits : 2 * p ≤ d) (links : h*a ≤ d + D*p)
    (volume : w ≤ J*(a+p)) :
    2*h*w ≤ J*(2+D+h)*d := by
  calc
    2*h*w ≤ 2*h*(J*(a+p)) :=
      mul_le_mul_of_nonneg_left volume (mul_nonneg (by decide) hp)
    _ = J*(2*(h*a) + h*(2*p)) := by ring
    _ ≤ J*(2*(d+D*p) + h*d) := by
      apply mul_le_mul_of_nonneg_left _ hJ
      exact add_le_add (mul_le_mul_of_nonneg_left links (by decide))
        (mul_le_mul_of_nonneg_left splits hp)
    _ = J*((2+h)*d + D*(2*p)) := by ring
    _ ≤ J*((2+h)*d + D*d) := by
      apply mul_le_mul_of_nonneg_left _ hJ
      exact add_le_add le_rfl (mul_le_mul_of_nonneg_left splits hD)
    _ = J*(2+D+h)*d := by ring

/-- Use successive integer thresholds. The history contains saved rows.
After a failed step every next negative lies below the saved positive.
Only the immediately next step needs this property. -/
theorem successful_step {X R C H : Type} [Preorder X] (q : ℕ) (hq : 0 < q)
    (pos : ℕ → H → R → X) (neg : ℕ → H → C → X)
    (save : ℕ → H → R → H) (start : H)
    (nest : ∀ i, i+1 < q → ∀ s r c, neg (i+1) (save i s r) c ≤ pos i s r)
    (b : X → ℕ) (anti : ∀ x y, x ≤ y → b y ≤ b x) (range : ∀ x, b x < q) :
    ∃ i, i < q ∧ ∃ s, (∀ r, b (pos i s r) ≤ i) ∧ (∀ c, i ≤ b (neg i s c)) := by
  classical
  by_contra fail
  have next : ∀ i, i < q → ∃ s, ∀ c, i ≤ b (neg i s c) := by
    intro i
    induction i with
    | zero => exact fun _ => ⟨start, fun _ => Nat.zero_le _⟩
    | succ i ih =>
      intro hi
      have prev : i < q := by omega
      obtain ⟨s, hs⟩ := ih prev
      have bad : ¬∀ r, b (pos i s r) ≤ i := fun good => fail ⟨i, prev, s, good, hs⟩
      obtain ⟨r, hr⟩ := not_forall.mp bad
      refine ⟨save i s r, fun c => ?_⟩
      exact le_trans (Nat.lt_of_not_ge hr) (anti _ _ (nest i hi s r c))
  have top : q-1 < q := by omega
  obtain ⟨s, hs⟩ := next _ top
  apply fail
  exact ⟨q-1, top, s, fun r => by have := range (pos (q-1) s r); omega, hs⟩

/-- Integer form of the uniform budget split. Lower coverage to 1/d.
B is a rounded log size and L the least supported scale. The large piece
hypothesis absorbs the additive constant at all scales at least L. -/
theorem uniform_bound (v n A d q M B L : ℕ)
    (hB : 0 < B) (hd : 0 < d) (hq : 0 < q) (hm : 1 ≤ M) (cost : v ≤ A*n) (ports : L ≤ B)
    (large : ∀ t, L ≤ t → t*(d*q) ≤ n → t ≤ M*B) :
    v ≤ A*(M+1)*d*q*B := by
  let t := n/(d*q)
  have hb : t ≤ M*B := by
    by_cases ht : L ≤ t
    · exact large t ht (Nat.div_mul_le_self _ _)
    · exact le_trans (le_trans (Nat.le_of_not_ge ht) ports) (Nat.le_mul_of_pos_left B hm)
  have mul : 0 < d*q := Nat.mul_pos hd hq
  have h1 : n < (t+1)*(d*q) := (Nat.div_lt_iff_lt_mul mul).mp (Nat.lt_succ_self t)
  calc
      v ≤ A*n := cost
      _ ≤ A*((t+1)*(d*q)) := Nat.mul_le_mul_left A (Nat.le_of_lt h1)
      _ ≤ A*((M*B+B)*(d*q)) :=
        Nat.mul_le_mul_left _ (Nat.mul_le_mul_right _ (Nat.add_le_add hb (by omega)))
      _ = A*(M+1)*d*q*B := by ring

#print axioms tuple_bridge
#print axioms round_cut
#print axioms successful_step
#print axioms uniform_bound
end UniformHost
