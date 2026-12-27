import Std

/-! Positive disagreements and transport of consecutive XOR histories. -/
namespace Ordered

def pos (p q : Bool) := p && (!q)

theorem gates : ∀ a b c d : Bool,
    (pos (a && b) (c && d) = true → pos a c = true ∨ pos b d = true) ∧
    (pos (a || b) (c || d) = true → pos a c = true ∨ pos b d = true) ∧
    (pos (!a) (!c) = pos c a) := by
  decide

theorem guard : ∀ p q a b : Bool,
    (pos (p && a) (q && b) = true ∧ pos a b = false) ↔
      (pos p q = true ∧ a = true ∧ b = true) := by
  decide

/-- A shared product cannot be one on a chain of pairs and zero on
    the middle diagonal. -/
theorem mixed {X : Type} (a b : X → Bool) (x y z : X)
    (left : (a x && b y) = true) (right : (a y && b z) = true) :
    (a y && b y) = true := by
  exact Bool.and_eq_true_iff.mpr
    ⟨(Bool.and_eq_true_iff.mp right).1, (Bool.and_eq_true_iff.mp left).2⟩

/-- Use the x-coordinate in rows 0 to T of the ordinary triangle. -/
theorem ordered {X : Type} (a b : Nat → Nat → X → Bool) (x y z : X)
    (l r : Nat → Nat) (s T : Nat) (st : s ≤ T)
    (split : l s < r s)
    (unit : ∀ t, s ≤ t → t < T → l (t+1) ≤ l t + 1 ∧ r t ≤ r (t+1))
    (left : ∀ t, s ≤ t → t ≤ T → (a t (l t) x && b t (l t) y) = true)
    (right : ∀ t, s ≤ t → t ≤ T → (a t (r t) y && b t (r t) z) = true)
    (zero : ∀ t i, s ≤ t → t ≤ T → (a t i y && b t i y) = false) :
    l T < r T := by
  have h : ∀ t, s ≤ t → t ≤ T → l t < r t := by
    intro t
    induction t with
    | zero =>
        intro hs _
        have e : s = 0 := by omega
        exact e ▸ split
    | succ t ih =>
        intro hs ht
        by_cases e : s = t+1
        · exact e ▸ split
        have u := unit t (by omega) (by omega)
        have h₀ := ih (by omega) (by omega)
        have ne : l (t+1) ≠ r (t+1) := by
          intro same
          have hr := right (t+1) hs ht
          rw [← same] at hr
          have both := mixed _ _ x y z (left (t+1) hs ht) hr
          rw [zero _ _ hs ht] at both
          contradiction
        omega
  exact h T st (Nat.le_refl _)

/-- For each successive pair of histories the first split may be at
    a different layer. Every pair reuses the middle private word. -/
theorem width {X : Type} (a b : Nat → Nat → X → Bool) (x : Nat → X)
    (path : Nat → Nat → Nat) (start : Nat → Nat) (T m W : Nat)
    (last : path m T < W)
    (time : ∀ i, i < m → start i ≤ T)
    (split : ∀ i, i < m → path i (start i) < path (i+1) (start i))
    (step : ∀ i t, i ≤ m → t < T → path i t ≤ path i (t+1) ∧
      path i (t+1) ≤ path i t + 1)
    (on : ∀ i t, i ≤ m → t ≤ T →
      (a t (path i t) (x i) && b t (path i t) (x (i+1))) = true)
    (zero : ∀ i t j, i < m → start i ≤ t → t ≤ T →
      (a t j (x (i+1)) && b t j (x (i+1))) = false) :
    m + 1 ≤ W := by
  have chain : ∀ i, i < m → path i T < path (i+1) T := by
    intro i hi
    apply ordered a b (x i) (x (i+1)) (x (i+2)) _ _ (start i) T
      (time i hi) (split i hi)
    · exact fun t _ ht => ⟨(step i t (by omega) ht).2, (step (i+1) t hi ht).1⟩
    · exact fun t _ ht => on i t (by omega) ht
    · exact fun t _ ht => on (i+1) t hi ht
    · exact fun t j hs ht => zero i t j hi hs ht
  have bound : ∀ i, i ≤ m → i ≤ path i T := by
    intro i
    induction i with
    | zero => intro; omega
    | succ i ih =>
        intro h
        have h₁ := ih (by omega)
        have h₂ := chain i h
        omega
  exact Nat.le_trans (Nat.succ_le_succ (bound m (Nat.le_refl m))) last

#print axioms gates
#print axioms guard
#print axioms mixed
#print axioms ordered
#print axioms width
end Ordered
