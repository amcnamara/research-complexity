import Cube

namespace Survivor.Control
open Function

variable {A Z : Type}

structure V (A Z : Type) where
  w : A → Bool
  r : Z → Bool
  dw : A → Bool
  dr : Z → Bool
  dp : Z → Bool

variable (live : Z → Bool) (β : A → Z) (γ : Z → A)

def aWord (R : Z → Bool) : V A Z :=
  ⟨fun _ => false,R,fun _ => false,fun _ => false,fun _ => false⟩

def s (x : V A Z) : V A Z :=
  ⟨fun b => x.r (β b),fun i => live i ^^ (x.r i && x.dr i),
    fun _ => false,fun _ => false,fun _ => false⟩

def p (y : V A Z) : V A Z :=
  ⟨fun b => y.w b && y.dw b,
    fun i => if live i then y.w (γ i) else y.w (γ i) && y.dp i,
    fun _ => false,fun _ => false,fun _ => false⟩

def constraint (R : Z → Bool) := ∀ i, R i = (live i && R (β (γ i)))

theorem allEdges (x y : V A Z) :
    (s live β x = y ∧ p live γ y = x) ↔
    ∃ R, constraint live β γ R ∧ x = aWord R ∧ y = s live β (aWord R) := by
  constructor
  · rintro ⟨rfl,h⟩
    have e : x = aWord x.r := by
      have w := congrArg V.w h
      have dw := congrArg V.dw h
      have dr := congrArg V.dr h
      have dp := congrArg V.dp h
      cases x
      simp [s,p] at w dw dr dp
      simp [aWord,← w,← dw,← dr,← dp]
    refine ⟨x.r,?_,e,congrArg _ e⟩
    intro i
    have m := congrFun (congrArg V.r h) i
    cases he : live i <;> simpa [s,p,he] using m.symm
  · rintro ⟨R,h,rfl,rfl⟩
    refine ⟨rfl,?_⟩
    simp [p,s,aWord]
    exact funext (fun i => (h i).symm)

theorem follow (R : Z → Bool) (h : constraint live β γ R)
    (i : Z) (onBit : R i = true) (n : Nat) :
    R ((β ∘ γ)^[n] i) = true ∧ live ((β ∘ γ)^[n] i) = true := by
  have one : ∀ j, R j = true → live j = true ∧ R ((β ∘ γ) j) = true := by
    intro j e
    exact Bool.and_eq_true _ _ |>.mp ((h j).symm.trans e)
  have run : ∀ t : Nat, R ((β ∘ γ)^[t] i) = true := by
    intro t
    induction t with
    | zero => exact onBit
    | succ t ih =>
      rw [iterate_succ_apply']
      exact (one _ ih).2
  exact ⟨run n,(one _ (run n)).1⟩

theorem broken
    (hits : ∀ i, live i = true → ∃ n, live ((β ∘ γ)^[n] i) = false)
    (R : Z → Bool) (h : constraint live β γ R) :
    R = fun _ => false := by
  funext i
  cases he : R i with
  | false => rfl
  | true =>
    obtain ⟨n,miss⟩ := hits i (follow live β γ R h i he 0).2
    have t := (follow live β γ R h i he n).2
    rw [miss] at t
    contradiction

theorem intact
    (cycle : ∀ i j, live i = true → live j = true → ∃ n, (β ∘ γ)^[n] i = j)
    (R : Z → Bool) (h : constraint live β γ R) :
    R = (fun _ => false) ∨ R = live := by
  by_cases h0 : ∃ i, R i = true
  · obtain ⟨i,hi⟩ := h0
    right
    funext j
    cases hj : live j with
    | false => simpa [hj] using h j
    | true =>
      obtain ⟨n,e⟩ := cycle i j (follow live β γ R h i hi 0).2 hj
      rw [← e]
      exact (follow live β γ R h i hi n).1
  left
  funext i
  cases he : R i
  · rfl
  · exact (h0 ⟨i,he⟩).elim

#print axioms allEdges
#print axioms broken
#print axioms intact
end Survivor.Control
