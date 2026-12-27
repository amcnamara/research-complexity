import Std

/-!
Full-product Index with output coarsening. The labels cost no extra nodes.
The PC degree lower bound and lifting theorem are parameters to this file.
Replays with Lean 4.19.0, independently of the upstream 4.29.0 library.
-/
namespace LiftSynth

structure Cover {X Y O : Type} (R : X → Y → O → Prop) (s : Nat) where
  left : Fin s → X → Prop
  right : Fin s → Y → Prop
  root : Fin s
  fullL : ∀ x, left root x
  fullR : ∀ y, right root y
  step : ∀ v, (∃ o, ∀ x, left v x → ∀ y, right v y → R x y o) ∨
    ∃ u w, u < v ∧ w < v ∧ ∀ x, left v x → ∀ y, right v y →
      (left u x ∧ right u y) ∨ (left w x ∧ right w y)

variable {I O P : Type} {s q m : Nat}

def index (q : Nat) (R : (I → Bool) → O → Prop)
    (x : I → Fin q) (y : I → Fin q → Bool) : O → Prop :=
  R (fun i => y i (x i))

def pad (y : I → Fin q → Bool) (i : I) (j : Fin m) : Bool :=
  if h : j.val < q then y i ⟨j.val, h⟩ else false

theorem pad_read (h : q ≤ m) (x : I → Fin q) (y : I → Fin q → Bool) :
    (fun i => pad y i (Fin.castLE h (x i))) = (fun i => y i (x i)) := by
  funext i
  simp [pad, Fin.castLE, (x i).isLt]

variable {S : (I → Bool) → O → Prop} {R : (I → Bool) → P → Prop}

def restrict (h : q ≤ m) (f : O → P) (hf : ∀ z o, S z o → R z (f o))
    (D : Cover (index m S) s) : Cover (index q R) s where
  left v x := D.left v (fun i => Fin.castLE h (x i))
  right v y := D.right v (pad y)
  root := D.root
  fullL _ := D.fullL _
  fullR _ := D.fullR _
  step := by
    intro v
    rcases D.step v with ⟨o,ho⟩ | ⟨u,w,hu,hw,child⟩
    · refine Or.inl ⟨f o, ?_⟩
      intro x hx y hy
      apply hf
      have hxy := ho _ hx _ hy
      unfold index at hxy
      rw [pad_read h x y] at hxy
      exact hxy
    · exact Or.inr ⟨u,w,hu,hw,fun _ hx _ hy => child _ hx _ hy⟩

/-- The existence quantifier for the alphabet comes before the DAG.
The output implication is pointwise for every possible terminal label. -/
theorem transfer (C a d : Nat) (f : O → P) (hf : ∀ z o, S z o → R z (f o))
    (prior : ∃ k : Nat, 0 < k ∧ k ≤ 2^(C*a) ∧
      ∀ t, Cover (index k R) t → 2^(a*d) < t)
    (hm : 2^(C*a) ≤ m) (D : Cover (index m S) s) :
    2^(a*d) < s := by
  obtain ⟨k,_,hk,bound⟩ := prior
  exact bound s (restrict (Nat.le_trans hk hm) f hf D)

#print axioms LiftSynth.pad_read
#print axioms LiftSynth.restrict
#print axioms LiftSynth.transfer
end LiftSynth
