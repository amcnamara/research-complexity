import Std

/- A queue contains remaining parents on the current level and children on the
   next level. The invariant can track disjoint tree blocks even if two blocks
   name the same Boolean column. Costs here are integral. -/
namespace Prune

structure Law (W : Type) (k fee loss base : Nat) where
  left : W → W
  right : W → W
  value : List W → Nat
  valid : Nat → List W → List W → Prop
  leaves : ∀ a, valid 0 a [] → a.length ≤ k → value a ≤ base
  descend : ∀ d b, valid (d+1) [] b → valid d b []
  split : ∀ d x a b, valid (d+1) (x::a) b →
    valid (d+1) a (left x :: right x :: b) ∧
    value (x :: (a ++ b)) ≤ value (a ++ (left x :: right x :: b)) + fee
  delete : ∀ d a b, valid (d+1) a b → a.length + b.length = k+1 →
    ∃ u v, valid (d+1) u v ∧ u.length ≤ a.length ∧ u.length + v.length = k ∧
      value (a ++ b) ≤ value (u ++ v) + loss

variable {W : Type} {k fee loss base : Nat} (L : Law W k fee loss base)

theorem step (d : Nat) (x : W) (a b : List W)
    (h : L.valid (d+1) (x::a) b) (size : (x::a).length + b.length ≤ k) :
    ∃ u v, L.valid (d+1) u v ∧ u.length ≤ a.length ∧ u.length + v.length ≤ k ∧
      L.value ((x::a) ++ b) ≤ L.value (u ++ v) + (fee + loss) := by
  obtain ⟨ok, cost⟩ := L.split d x a b h
  let c := L.left x :: L.right x :: b
  change L.value ((x::a) ++ b) ≤ L.value (a ++ c) + fee at cost
  have sz : a.length + c.length ≤ k+1 := by
    simp only [List.length_cons] at size
    simp only [c, List.length_cons]
    omega
  by_cases overflow : a.length + c.length = k+1
  · obtain ⟨u, v, good, old, total, budget⟩ := L.delete d a c ok overflow
    exact ⟨u,v,good,old,by omega,by omega⟩
  · exact ⟨a,c,ok,Nat.le_refl _,by omega,by omega⟩

theorem bound (d : Nat) (a : List W) (ok : L.valid d a []) (size : a.length ≤ k) :
    L.value a ≤ base + d * (k * (fee + loss)) := by
  induction d generalizing a with
  | zero => simpa using L.leaves a ok size
  | succ d ih =>
    have layer : ∀ n (u v : List W), L.valid (d+1) u v →
        u.length ≤ n → u.length + v.length ≤ k →
        L.value (u ++ v) ≤ base + d * (k * (fee + loss)) + n * (fee + loss) := by
      intro n
      induction n with
      | zero =>
        intro u v h hu ht
        have hz : u = [] := List.length_eq_zero_iff.mp (by omega)
        subst u
        simpa using ih v (L.descend d v h) (by omega)
      | succ n next =>
        intro u v h hu ht
        cases u with
        | nil =>
          have q := ih v (L.descend d v h) (by omega)
          simp only [List.nil_append]
          omega
        | cons x a =>
          obtain ⟨u',v',good,smaller,fits,budget⟩ := step L d x a v h ht
          simp only [List.length_cons] at hu
          have q := next u' v' good (by omega) fits
          rw [Nat.succ_mul]
          omega
    have full := layer k a [] ok size (by simpa)
    rw [Nat.succ_mul, ← Nat.add_assoc]
    simpa using full

#print axioms step
#print axioms bound

end Prune
