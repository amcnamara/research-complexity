import Mathlib.Data.Nat.Find
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Uniform placement of a large mixed sum in one of the two cell counts.
The square residue lift and the analytic supply are separate arguments. -/
namespace BalanceMany

variable {c η J n Z r B x h s₀ : ℕ}

def width (J η : ℕ) := 6*J+10*η

/-- When n is above the desired interval, approximate from below by a square.
Otherwise round up using η times a square. Only two classes mod 3 are needed. -/
theorem place (hη : 1 ≤ η) (cap : 6*c*η ≤ J^2)
    (hn : n ≤ 5*c) (hz : Z ≤ 5*c) (hr : r ≤ 1) :
    ∃ s k : ℕ, Z ≤ s ∧ s ≤ Z + width J η ∧
      (n = s + (3*k+r)^2 ∨ s = n + η*(3*k+r)^2) := by
  unfold width
  by_cases hi : Z + r^2 ≤ n
  · have ex : ∃ i : ℕ, n < Z + (3*i+r)^2 :=
      ⟨n+1, by nlinarith⟩
    let i := Nat.find ex
    have here : n < Z + (3*i+r)^2 := Nat.find_spec ex
    have pos : i ≠ 0 := by
      intro e
      simp [e] at here
      omega
    let k := i-1
    have ek : i = k+1 := by unfold k; omega
    have prev : Z + (3*k+r)^2 ≤ n :=
      le_of_not_gt (Nat.find_min ex (show k < i by omega))
    have ub : (3*k+r)^2 ≤ J^2 := by
      have mul := Nat.mul_le_mul_left (6*c) hη
      omega
    have bound : 3*k+r ≤ J := by nlinarith
    rw [ek, show (3*(k+1)+r)^2 = (3*k+r)^2+6*(3*k+r)+9 by ring] at here
    exact ⟨n - (3*k+r)^2,k,by omega,by omega,Or.inl (by omega)⟩
  · have ex : ∃ i : ℕ, Z ≤ n + η*(3*i+r)^2 := by
      refine ⟨Z+1, ?_⟩
      have e : Z ≤ (3*(Z+1)+r)^2 := by nlinarith
      have mul := Nat.mul_le_mul_right ((3*(Z+1)+r)^2) hη
      omega
    let i := Nat.find ex
    have here : Z ≤ n + η*(3*i+r)^2 := Nat.find_spec ex
    refine ⟨n + η*(3*i+r)^2,i,here,?_,Or.inr rfl⟩
    by_cases e : i = 0
    · have r2 : r^2 ≤ 1 := by nlinarith
      have mul := Nat.mul_le_mul_left η r2
      simp only [e, mul_zero, zero_add]
      omega
    let k := i-1
    have ek : i = k+1 := by unfold k; omega
    have prev : n + η*(3*k+r)^2 < Z :=
      lt_of_not_ge (Nat.find_min ex (show k < i by omega))
    have bound : η*(3*k+r) ≤ J := by
      have small : η*(3*k+r)^2 ≤ 6*c := by omega
      have sq : (η*(3*k+r))^2 ≤ J^2 := calc
        _ = η*(3*k+r)^2*η := by ring
        _ ≤ 6*c*η := Nat.mul_le_mul_right η small
        _ ≤ J^2 := cap
      nlinarith
    rw [ek, show η*(3*(k+1)+r)^2 = η*(3*k+r)^2+6*(η*(3*k+r))+9*η by ring]
    omega

/-- A legal count avoids the exceptional two spare vertices. -/
def fits (c x h s i : ℕ) : Prop :=
  (i = 0 ∧ 3 ≤ 2*h+s+1 ∧ h+s ≤ x) ∨
  (i = 1 ∧ 2*(c-h)+2 ≤ s ∧ s ≤ x+(c-h))

theorem cover (hc : c = 2*B+1) (hh : h < c) (hx : x < c)
    (hs : 2 ≤ s₀) (high : B+s₀+width J η+2 ≤ x)
    (hη : 1 ≤ η) (cap : 6*c*η ≤ J^2)
    (hn : n+1 ≤ 5*c) (hr : r ≤ 1) :
    ∃ i s k : ℕ, s₀ ≤ s ∧ fits c x h s i ∧
      (n+i = s+(3*k+r)^2 ∨ s = n+i+η*(3*k+r)^2) := by
  by_cases lower : h+s₀+width J η ≤ x
  · obtain ⟨s,k,lo,up,g⟩ := place (n:=n+0) (Z:=s₀) hη cap (by omega) (by omega) hr
    exact ⟨0,s,k,lo,Or.inl ⟨rfl,by omega,by omega⟩,g⟩
  · obtain ⟨s,k,lo,up,g⟩ :=
      place (Z:=max s₀ (2*(c-h)+2)) hη cap hn (by omega) hr
    exact ⟨1,s,k,by omega,Or.inr ⟨rfl,by omega,by omega⟩,g⟩

#print axioms place
#print axioms cover
end BalanceMany
