import Cross

open TotalCode
namespace AnchoredLayer
variable {I : Type}

theorem dropAtMost (l : List I) (nd : l.Nodup) (z : Word I) (i : I) :
    size l z ≤ size l (del z i) + 1 := by
  classical
  induction l with
  | nil => simp [size]
  | cons a l ih =>
    obtain ⟨out, distinct⟩ := List.nodup_cons.mp nd
    by_cases h : a = i
    · subst a
      have eq : size l (del z i) = size l z := by
        unfold size
        congr 1
        apply List.filter_congr
        intro j m
        have ne : j ≠ i := fun e => out (e ▸ m)
        simp [del,ne]
      simp only [size,List.filter_cons,del] at eq ⊢
      by_cases on : z i <;> simp [on] at eq ⊢ <;> omega
    · specialize ih distinct
      simp only [size,List.filter_cons,del] at ih ⊢
      by_cases on : z a <;> simp [on,h] at ih ⊢ <;> omega

theorem oversized (l : List I) (nd : l.Nodup) (u : Gate I) (a : Nat)
    (accept : ∀ x, a < size l x → u x)
    (h : Nat) (z : Word I) (big : a+h < size l z) :
    prune l u a h z := by
  classical
  induction h generalizing z with
  | zero => exact accept z big
  | succ h ih =>
    have passed : (fun i => prune l u a h (del z i)) = (fun _ => True) := by
      funext i
      exact propext ⟨fun _ => trivial, fun _ =>
        ih (del z i) (by have := dropAtMost l nd z i; omega)⟩
    simp only [prune,passed]
    have all : ∀ xs : List I, size xs (fun _ => True) = xs.length := by
      intro xs
      induction xs with
      | nil => rfl
      | cons i xs step => simp [size, List.filter_cons] at step ⊢
    exact ⟨accept z (by omega),by rw [all]; omega⟩

theorem bothOutside (m r k a b d w h : Nat)
    (budget : a+b+1+d=m) (gap : d+1=(r+1)*k)
    (low : a+k ≤ w) (high : w ≤ a+r*k) (early : h < k) :
    a+h < w ∧ b+h < m-w := by
  rw [Nat.succ_mul] at gap
  omega

theorem charge (r k d : Nat) (gap : d+1=(r+1)*k)
    (narrow : k < r) (pos : 1 ≤ k) : d / r = k := by
  have hr : 0 < r := by omega
  rw [Nat.succ_mul, Nat.mul_comm r k] at gap
  have lo : k ≤ d / r := (Nat.le_div_iff_mul_le hr).mpr (by omega)
  have hi : d / r < k+1 := (Nat.div_lt_iff_lt_mul hr).mpr (by rw [Nat.succ_mul]; omega)
  omega

/-- With all summary bits constant on the chosen layer, a term is either
    disabled or is a conjunction of some fixed input positions. -/
theorem identifies (layer positive : Word I → Prop) (x term : Word I)
    (dense : ∀ t, sub t x → t ≠ x → ∃ y, layer y ∧ sub t y ∧ ¬positive y)
    (covers : sub term x)
    (safe : ∀ y, layer y → sub term y → positive y) : term = x := by
  apply Classical.byContradiction
  intro ne
  obtain ⟨y,ok,below,no⟩ := dense term covers ne
  exact no (safe y ok below)

#print axioms dropAtMost
#print axioms oversized
#print axioms bothOutside
#print axioms charge
#print axioms identifies
end AnchoredLayer

namespace AnchoredLayer
open TotalCode
variable {I : Type}

/-- Two assignments satisfying a signed conjunction force it throughout
    the Boolean interval between their intersection and their union. -/
def cube (yes no z : Word I) := sub yes z ∧ sub no (bar z)

theorem bridge (yes no x y z : Word I)
    (atX : cube yes no x) (atY : cube yes no y)
    (low : ∀ i, x i → y i → z i) (high : ∀ i, z i → x i ∨ y i) :
    cube yes no z := by
  constructor
  · exact fun i p => low i (atX.1 i p) (atY.1 i p)
  intro i p h
  exact (high i h).elim (atX.2 i p) (atY.2 i p)

theorem distinctTerms (selected legal : Word I → Prop)
    (swap : ∀ x y, selected x → selected y → x ≠ y →
      ∃ z, ¬legal z ∧ (∀ i, x i → y i → z i) ∧ (∀ i, z i → x i ∨ y i))
    (yes no x y : Word I) (valid : ∀ z, cube yes no z → legal z)
    (px : selected x) (py : selected y) (tx : cube yes no x) (ty : cube yes no y) :
    x = y := by
  apply Classical.byContradiction
  intro ne
  obtain ⟨z,bad,lo,hi⟩ := swap x y px py ne
  exact bad (valid z (bridge yes no x y z tx ty lo hi))

#print axioms bridge
#print axioms distinctTerms
end AnchoredLayer
