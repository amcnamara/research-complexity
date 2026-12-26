import Std.Tactic

/- For equal finite shores a matching saturating all rows is perfect.
   The extension/restriction argument itself works for arbitrary types. -/
namespace Padding

def Covers {α : Type} (R : α → α → Prop) : Prop :=
  ∃ f : α → α, (∀ i j, f i = f j → i = j) ∧ ∀ i, R i (f i)

variable {α β : Type}

def block (R : α → α → Prop) (D : β → Sum α β → Prop) :
    Sum α β → Sum α β → Prop
  | .inl i, .inl j => R i j
  | .inl _, .inr _ => False
  | .inr i, j => D i j

theorem preserve (R : α → α → Prop) (D : β → Sum α β → Prop)
    (diagonal : ∀ i, D i (.inr i)) :
    Covers (block R D) ↔ Covers R := by
  constructor
  · rintro ⟨f, inj, good⟩
    let g (i : α) := match f (.inl i) with
      | .inl j => j
      | .inr _ => i
    have eq (i : α) : f (.inl i) = .inl (g i) := by
      have hi := good (.inl i)
      unfold g
      cases h : f (.inl i) with
      | inl j => rfl
      | inr j => simp [h, block] at hi
    refine ⟨g, ?_, ?_⟩
    · intro i j same
      apply Sum.inl.inj (β := β)
      apply inj
      rw [eq i, eq j, same]
    · intro i
      have hi := good (.inl i)
      rw [eq i] at hi
      exact hi
  · rintro ⟨f, inj, good⟩
    refine ⟨Sum.map f id, ?_, ?_⟩
    · intro i j
      cases i <;> cases j <;> simp [Sum.map]
      apply inj
    · intro i
      cases i with
      | inl i => exact good i
      | inr i => exact diagonal i

/-- r and c count common rows and columns in the free square.
    Either one common one per padded row is affordable, or we can
    choose all its diagonal columns outside the common set. -/
theorem majority_margins (m t u k r c p delta : Nat)
    (order : t ≤ u) (size : p = t/2 + 1)
    (side : k + (t+1)/2 = m + delta) (above : 0 < delta)
    (rows : t + k ≤ m + r) (cols : u + k ≤ m + c) (inside : c ≤ u)
    (except : ¬(delta = 1 ∧ t = u ∧ t%2 = 1 ∧ m-t < p)) :
    p ≤ r ∧ t < 2*p ∧ u < 2*c ∧
    (2*(u-c+1) ≤ u ∨ (p ≤ k-c ∧ 2*(u-c) ≤ u)) := by
  omega

theorem exception_dimensions (m t k p : Nat)
    (size : p = t/2+1) (odd : t%2 = 1)
    (fit : t ≤ m) (small : m-t < p) (side : k + (t+1)/2 = m + 1) :
    k ≤ t ∧ k = p+(m-t) ∧ m-k = p-1 ∧ t < 2*p := by
  omega

/-- Every empty Hall rectangle either avoids the p high-degree rows,
    or misses their neighbors on the opposite shore. -/
theorem small_shore (k p a b : Nat)
    (dichotomy : a+p ≤ k ∨ b+p ≤ k) : min a b ≤ k-p := by
  omega

/-- K counts free cells, b is the smallest allowed exterior weight,
    and a an actual exterior weight.
    The hypotheses on zeros and weights are supplied by the graph proof. -/
theorem median_margins (N K k a b zeros : Nat)
    (partition : K + a + zeros = N) (large : N/2 < K)
    (zero_bound : k ≤ zeros) (pad : b ≤ a) :
    a + k ≤ N/2 ∧
    ∀ edges missing : Nat, edges + missing = K →
      (missing < K + b - N/2 ↔ N/2 < b + edges) ∧
      (missing < K + b - N/2 → N/2 < a + edges) := by
  constructor
  · omega
  intro edges missing h
  omega

end Padding

#print axioms Padding.preserve
#print axioms Padding.majority_margins
#print axioms Padding.exception_dimensions
#print axioms Padding.small_shore
#print axioms Padding.median_margins
