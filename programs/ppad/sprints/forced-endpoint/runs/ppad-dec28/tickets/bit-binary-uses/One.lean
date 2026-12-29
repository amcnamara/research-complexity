import Two

/-! The joint distance argument adapted from TwoReads.joint, using one
    total occurrence instead of two. The maps can have arbitrary arities. -/
namespace TwoUses
open TwoReads
variable {ι : Type} {l : List ι} {F G : Word ι → Word ι} {A B : Rows ι}

def Single (l : List ι) (A B : Rows ι) :=
  ∀ j, total l (fun r => (A r j).toNat + (B r j).toNat) ≤ 1

theorem oneBound (all : ∀ i, i ∈ l) (hf : Supported F A) (hg : Supported G B)
    (budget : Single l A B) (x y : Word ι) :
    dist l (F x) (F y) + dist l (G x) (G y) ≤ dist l x y := by
  have sum := Nat.add_le_add (mono l (row_le all hf x y)) (mono l (row_le all hg x y))
  refine Nat.le_trans sum ?_
  rw [swap l l (reads A x y), swap l l (reads B x y), ← add]
  apply mono
  intro j
  rw [← add]
  unfold reads diff
  cases x j ^^ y j with
  | false => simp [total]
  | true =>
    have h : ∀ a b : Bool,
        (if a then 1 else 0) + (if b then 1 else 0) = a.toNat + b.toNat := by decide
    simp only [Bool.toNat_true,h]
    exact budget j

/-- Two steps suffice. Even fixing the source under G is unnecessary. -/
theorem noThird (all : ∀ i, i ∈ l) (hf : Supported F A) (hg : Supported G B)
    (budget : Single l A B) (x u v : Word ι) (first : F x = u)
    (depart : u ≠ x) (back : G u = x) (step : F u = v) (prev : G v = u) :
    G (F v) ≠ v := by
  intro third
  have a := oneBound all hf hg budget x u
  have b := oneBound all hf hg budget u v
  rw [first,step] at a
  rw [step,back,prev] at b
  have eq : v = F v := by
    apply Classical.byContradiction
    intro ne
    have := dist_pos all ne
    omega
  have uv : u = v := prev.symm.trans ((congrArg G eq).trans third)
  exact depart (prev.symm.trans ((congrArg G uv.symm).trans back))

#print axioms oneBound
#print axioms noThird
end TwoUses
