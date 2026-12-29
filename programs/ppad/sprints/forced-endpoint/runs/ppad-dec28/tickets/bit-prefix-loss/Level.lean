import Std

/- A whole level is split before any deletion. 'valid d xs' means that
   xs names distinct nodes exactly d levels above the chosen leaves. -/
namespace WholeLevel

structure Law (W : Type) (k loss base : Nat) where
  valid : Nat → List W → Prop
  cost : List W → Nat
  leaf : ∀ xs, valid 0 xs → xs.length ≤ k → cost xs ≤ base
  split : ∀ d xs, valid (d+1) xs → xs.length ≤ k →
    ∃ ys, valid d ys ∧ ys.length = 2 * xs.length ∧ cost xs ≤ cost ys + xs.length
  drop : ∀ d ys, valid d ys → k < ys.length → ys.length ≤ 2*k →
    ∃ zs, valid d zs ∧ zs.length + 1 = ys.length ∧ cost ys ≤ cost zs + loss

variable {W : Type} {k loss base : Nat} (L : Law W k loss base)

theorem trim (d j : Nat) (xs : List W) (h : L.valid d xs)
    (bound : xs.length ≤ 2*k) (extra : xs.length ≤ k+j) :
    ∃ ys, L.valid d ys ∧ ys.length ≤ k ∧ L.cost xs ≤ L.cost ys + j * loss := by
  induction j generalizing xs with
  | zero => exact ⟨xs, h, by omega, by simp⟩
  | succ j ih =>
    by_cases enough : xs.length ≤ k
    · exact ⟨xs, h, enough, Nat.le_add_right _ _⟩
    obtain ⟨ys,ok,n,c⟩ := L.drop d xs h (by omega) bound
    obtain ⟨zs,hz,nz,cz⟩ := ih ys ok (by omega) (by omega)
    rw [Nat.succ_mul]
    exact ⟨zs,hz,nz,by omega⟩

theorem descend (d : Nat) (xs : List W) (h : L.valid d xs) (size : xs.length ≤ k) :
    L.cost xs ≤ base + d * (k * (1 + loss)) := by
  induction d generalizing xs with
  | zero => simpa using L.leaf xs h size
  | succ d ih =>
    obtain ⟨ys,valid,len,cost⟩ := L.split d xs h size
    obtain ⟨zs,hz,nz,cz⟩ := trim L d k ys valid (by omega) (by omega)
    have prior := ih zs hz nz
    rw [Nat.mul_add k 1 loss, Nat.mul_one] at prior
    rw [Nat.succ_mul, Nat.mul_add k 1 loss, Nat.mul_one]
    omega

#print axioms trim
#print axioms descend
end WholeLevel
