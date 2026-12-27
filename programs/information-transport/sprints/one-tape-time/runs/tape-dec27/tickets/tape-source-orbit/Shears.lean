import Windows
import OrbitRows

/-!
On the identity donor the row action changes a target vector by
a linear function of the tag. Every tag and every target lane is
available in every period. None of the tag bits changes.
-/
namespace OrbitTrade
open Adaptive Finset
open scoped Classical
noncomputable section

variable {n m a t q L : ℕ}
abbrev Vec (t : ℕ) := Fin t → Bit
abbrev Shift (a t : ℕ) := Vec a →ₗ[Bit] Vec t

def shear (u : Shift a t) (x : Vec a × Vec t) : Vec a × Vec t :=
  (x.1,x.2 + u x.1)

theorem involution (u : Shift a t) : Function.Involutive (shear u) := by
  rintro ⟨v,y⟩
  change (v,y + u v + u v) = (v,y)
  have e : ∀ z : Bit, z+z = 0 := by decide
  have zero : u v + u v = 0 := funext fun i => e _
  rw [add_assoc,zero,add_zero]

abbrev Pos (n : ℕ) := Fin (2^n)
variable (tag : Pos n → Vec a) (target : Pos n → Option (Fin t)) (orig : Pos n → Bit)

def changed (u : Shift a t) : Word (2^n) := fun i =>
  readBit (orig i + (match target i with
    | none => 0
    | some j => u (tag i) j))

variable (r : Pos n → Fin m)

theorem perPeriod
    (full : ∀ k v j, ∃ i, r i = k ∧ tag i = v ∧ target i = some j)
    {u v : Shift a t} (ne : u ≠ v) (k : Fin m) :
    ∃ i, r i = k ∧ changed tag target orig u i ≠ changed tag target orig v i := by
  by_contra! same
  apply ne
  apply LinearMap.ext
  intro b
  funext j
  obtain ⟨i,ri,ti,li⟩ := full k b j
  have h := congrArg bit (same i ri)
  simp only [changed,li,ti,bit_read] at h
  exact add_left_cancel h

theorem sharedCell {T W : ℕ} (pos : 0 < T) (live : 0 < m)
    (ord : ∀ i, (r i).val = i.val / T)
    (zero : ∀ i : Pos n, i.val % T < W → tag i = 0)
    (u v : Shift a t) (s : Set (Pos n))
    (span : ∀ x ∈ s, ∀ y ∈ s, tag x ≠ 0 → tag y ≠ 0 → y.val ≤ x.val + W) :
    confined r (changed tag target orig u) (changed tag target orig v) s := by
  have late (i : Pos n) (h : tag i ≠ 0) : W ≤ i.val % T :=
    le_of_not_gt fun e => h (zero i e)
  have nz (i : Pos n) (h : changed tag target orig u i ≠ changed tag target orig v i) :
      tag i ≠ 0 := by
    intro he
    apply h
    simp only [changed,he,map_zero]
  by_cases ex : ∃ i ∈ s, tag i ≠ 0
  · obtain ⟨i,hi,ti⟩ := ex
    refine ⟨r i,?_⟩
    intro j hj diff
    have tj := nz j diff
    apply Fin.ext
    rw [ord,ord]
    exact Nat.le_antisymm (commonPeriod pos (late j tj) (span i hi j hj ti tj))
      (commonPeriod pos (late i ti) (span j hj i hi tj ti))
  exact ⟨⟨0,live⟩,fun i hi diff => (ex ⟨i,hi,nz i diff⟩).elim⟩

variable {Ω : Type} [Fintype Ω]

theorem shearBound {T W : ℕ} (S : ℕ)
    (full : ∀ k v j, ∃ i, r i = k ∧ tag i = v ∧ target i = some j)
    (pt : 0 < T) (live : 0 < m) (ord : ∀ i, (r i).val = i.val / T)
    (zero : ∀ i : Pos n, i.val % T < W → tag i = 0)
    (maps : Fin L → Shift a t) (inj : Function.Injective maps)
    (w : Ω → ℝ) (s : Ω → Fin q → Finset (Term (Pos n) Bool))
    (room : 2*descriptions n S < 2^m)
    (pos : ∀ o, 0 ≤ w o) (tot : ∑ o, w o = 1) (two : 2 ≤ L)
    (comp : ∀ i, 1/2 ≤ mass w
      (accepts (fun o b => branch (s o b)) (changed tag target orig (maps i))))
    (span : ∀ o b, ∀ f ∈ s o b, ∀ x ∈ f.view, ∀ y ∈ f.view, tag x ≠ 0 →
      tag y ≠ 0 → y.val ≤ x.val + W) :
    ∃ y, y ∉ yes (ordinary n) S ∧ (L:ℝ) - 2*q ≤ 2*(L*(L-1:ℝ)) *
        mass w (accepts (fun o b => branch (s o b)) y) := by
  have size := (Nat.mul_le_mul_left 2 (yesSize (ordinary n) S)).trans_lt room
  refine lowerBound w s _ _ r size pos tot two comp ?_ ?_
  · intro i j ne
    exact perPeriod tag target orig r full (inj.ne ne)
  intro i j _ o b f hf
  exact sharedCell tag target orig r pt live ord zero _ _ _ (span o b f hf)

end
end OrbitTrade
#print axioms OrbitTrade.involution
#print axioms OrbitTrade.perPeriod
#print axioms OrbitTrade.sharedCell
#print axioms OrbitTrade.shearBound
