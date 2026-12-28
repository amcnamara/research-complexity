import Std

/- No global commutation. H and V need only commute in the square of
   normal words avoiding the exceptional set. Powers along a row or the
   central column supply right and up0. -/
namespace Penalty
variable {α : Type}

def InBox (r : Nat) (x : Int) := -(r:Int) ≤ x ∧ x ≤ (r:Int)

theorem vertical {H V : α → α} {f : Int → Int → α} {r : Nat}
    (hinj : ∀ x y, H x = H y → x = y)
    (right : ∀ i j, H (f i j) = f (i+1) j)
    (up0 : ∀ j, V (f 0 j) = f 0 (j+1))
    (comm : ∀ i j, InBox r i → InBox r j → H (V (f i j)) = V (H (f i j)))
    (i j : Int) (hi : InBox r i) (hj : InBox r j) :
    V (f i j) = f i (j+1) := by
  have claim : ∀ k : Nat, ∀ x : Int, InBox r x → InBox k x →
      V (f x j) = f x (j+1) := by
    intro k
    induction k with
    | zero =>
      intro x _ hx
      unfold InBox at hx
      have : x = 0 := by omega
      subst x
      exact up0 _
    | succ k ih =>
      intro x hx hk
      unfold InBox at hx hk
      by_cases z : x = 0
      · subst x
        exact up0 _
      by_cases p : 0 < x
      · have h : InBox r (x-1) := by unfold InBox; omega
        have eq := comm (x-1) j h hj
        rw [right, ih (x-1) h (by unfold InBox; omega), right] at eq
        rw [show x - 1 + 1 = x by omega] at eq
        exact eq.symm
      · apply hinj
        rw [comm x j hx hj, right, right]
        exact ih (x+1) (by unfold InBox; omega) (by unfold InBox; omega)
  exact claim r i hi hi

inductive Route (H V : α → α) (x : α) : Nat → α → Prop where
  | start : Route H V x 0 x
  | step {k : Nat} {y z : α} : Route H V x k y →
      (H y = z ∨ H z = y ∨ V y = z ∨ V z = y) → Route H V x (k+1) z

/-- If any short route meets the exceptional set then so does a normal word. -/
theorem normal {H V : α → α} {f : Int → Int → α} {r : Nat}
    (hinj : ∀ x y, H x = H y → x = y)
    (vinj : ∀ x y, V x = V y → x = y)
    (right : ∀ i j, H (f i j) = f (i+1) j)
    (up0 : ∀ j, V (f 0 j) = f 0 (j+1))
    (bad : α → Prop)
    (comm : ∀ x, ¬bad x → H (V x) = V (H x))
    {k : Nat} {y : α} (route : Route H V (f 0 0) k y)
    (short : k ≤ r) (fails : bad y) :
    ∃ i j, InBox r i ∧ InBox r j ∧ bad (f i j) := by
  classical
  by_cases found : ∃ i j, InBox r i ∧ InBox r j ∧ bad (f i j)
  · exact found
  have localComm : ∀ i j, InBox r i → InBox r j → H (V (f i j)) = V (H (f i j)) :=
    fun i j hi hj => comm _ (fun b => found ⟨i,j,hi,hj,b⟩)
  have up := vertical hinj right up0 localComm
  have norm : ∀ {a z}, Route H V (f 0 0) a z → a ≤ r →
      ∃ i j, InBox a i ∧ InBox a j ∧ f i j = z := by
    intro a z path
    induction path with
    | start => exact fun _ => ⟨0,0,by unfold InBox; omega,by unfold InBox; omega,rfl⟩
    | @step b u v prev edge ih =>
      intro bound
      obtain ⟨i,j,hi,hj,eq⟩ := ih (by omega)
      subst u
      unfold InBox at hi hj
      rcases edge with e|e|e|e
      · exact ⟨i+1,j,by unfold InBox; omega,by unfold InBox; omega,(right i j).symm.trans e⟩
      · refine ⟨i-1,j,by unfold InBox; omega,by unfold InBox; omega,hinj _ _ ?_⟩
        rw [e,right,show i-1+1=i by omega]
      · refine ⟨i,j+1,by unfold InBox; omega,by unfold InBox; omega,?_⟩
        rw [up i j (by unfold InBox; omega) (by unfold InBox; omega)] at e
        exact e
      · refine ⟨i,j-1,by unfold InBox; omega,by unfold InBox; omega,vinj _ _ ?_⟩
        rw [e,up i (j-1) (by unfold InBox; omega) (by unfold InBox; omega),
            show j-1+1=j by omega]
  obtain ⟨i,j,hi,hj,eq⟩ := norm route short
  unfold InBox at hi hj
  exact ⟨i,j,by unfold InBox; omega,by unfold InBox; omega,eq.symm ▸ fails⟩

#print axioms vertical
#print axioms normal
end Penalty
