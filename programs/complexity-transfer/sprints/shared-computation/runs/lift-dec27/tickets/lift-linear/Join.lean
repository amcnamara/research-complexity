import Address

/-! One binary row decision per join. A local root has to contain its
    promised rows. The graph may contain any other valid rectangles. -/
namespace LiftLinear

open LiftSynth

variable {X Y O : Type} {s t : Nat}

structure Local (R : X → Y → O → Prop) (P : X → Prop) (n : Nat) where
  left : Fin n → X → Prop
  right : Fin n → Y → Prop
  root : Fin n
  fullL : ∀ x, P x → left root x
  fullR : ∀ y, right root y
  step : ∀ v, (∃ o, ∀ x, left v x → ∀ y, right v y → R x y o) ∨
    ∃ u w, u < v ∧ w < v ∧ ∀ x, left v x → ∀ y, right v y →
      (left u x ∧ right u y) ∨ (left w x ∧ right w y)

variable {R : X → Y → O → Prop} {P Q : X → Prop}

def localize (D : Cover (fun x : Subtype P => R x.val) s) : Local R P s where
  left v x := ∃ h, D.left v ⟨x,h⟩
  right := D.right
  root := D.root
  fullL x h := ⟨h, D.fullL _⟩
  fullR := D.fullR
  step := by
    intro v
    rcases D.step v with ⟨o,f⟩ | ⟨u,w,i,j,f⟩
    · exact .inl ⟨o,fun x ⟨h,hx⟩ => f ⟨x,h⟩ hx⟩
    · refine .inr ⟨u,w,i,j,?_⟩
      rintro x ⟨h,hx⟩ y hy
      rcases f ⟨x,h⟩ hx y hy with ⟨l,r⟩ | ⟨l,r⟩
      · exact .inl ⟨⟨h,l⟩,r⟩
      · exact .inr ⟨⟨h,l⟩,r⟩

private def rowsOrCols {A : Type} (up : A) (l : Fin s → A) (r : Fin t → A) :
    Fin (s+t+1) → A :=
  Fin.lastCases (motive := fun _ => A) up (Fin.addCases (motive := fun _ => A) l r)

def join (D : Local R P s) (F : Local R Q t) {U : X → Prop}
    (split : ∀ x, U x → P x ∨ Q x) : Local R U (s+t+1) where
  left := rowsOrCols U D.left F.left
  right := rowsOrCols (fun _ => True) D.right F.right
  root := Fin.last _
  fullL := by simp [rowsOrCols]
  fullR := by simp [rowsOrCols]
  step := by
    intro v
    induction v using Fin.lastCases with
    | last =>
      refine .inr ⟨(D.root.castAdd t).castSucc,(F.root.natAdd s).castSucc,
        Fin.castSucc_lt_last _,Fin.castSucc_lt_last _,?_⟩
      simp only [rowsOrCols,Fin.lastCases_last,Fin.lastCases_castSucc,
        Fin.addCases_left,Fin.addCases_right]
      intro x hx y _
      exact (split x hx).elim (fun h => .inl ⟨D.fullL x h,D.fullR y⟩)
        (fun h => .inr ⟨F.fullL x h,F.fullR y⟩)
    | cast v =>
      induction v using Fin.addCases with
      | left v =>
        rcases D.step v with ⟨o,f⟩ | ⟨u,w,i,j,f⟩
        · refine .inl ⟨o,?_⟩
          simpa only [rowsOrCols,Fin.lastCases_castSucc,Fin.addCases_left] using f
        · refine .inr ⟨(u.castAdd t).castSucc,(w.castAdd t).castSucc,i,j,?_⟩
          simpa only [rowsOrCols,Fin.lastCases_castSucc,Fin.addCases_left] using f
      | right v =>
        rcases F.step v with ⟨o,f⟩ | ⟨u,w,i,j,f⟩
        · refine .inl ⟨o,?_⟩
          simpa only [rowsOrCols,Fin.lastCases_castSucc,Fin.addCases_right] using f
        · refine .inr ⟨(u.natAdd s).castSucc,(w.natAdd s).castSucc,
            Nat.add_lt_add_left i s,Nat.add_lt_add_left j s,?_⟩
          simpa only [rowsOrCols,Fin.lastCases_castSucc,Fin.addCases_right] using f

variable {A : Type} (parts : A → X → Prop)
    (graphs : ∀ i, Local R (parts i) s)

include graphs in
theorem many (ids : List A) (h : ids ≠ []) :
    ∃ n, n+1 = ids.length * (s+1) ∧
      Nonempty (Local R (fun x => ∃ i ∈ ids, parts i x) n) := by
  induction ids with
  | nil => contradiction
  | cons i is ih =>
    by_cases hi : is = []
    · subst is
      refine ⟨s,by simp,?_⟩
      simpa using (show Nonempty (Local R (parts i) s) from ⟨graphs i⟩)
    · obtain ⟨n,en,⟨D⟩⟩ := ih hi
      refine ⟨n+s+1,?_,⟨join D (graphs i) ?_⟩⟩
      · rw [List.length_cons,Nat.add_mul,← en,Nat.one_mul]
        omega
      · rintro x ⟨j,hj,hx⟩
        rcases List.mem_cons.mp hj with rfl | h'
        · exact .inr hx
        · exact .inl ⟨j,h',hx⟩

include graphs in
theorem assemble (ids : List A) (h : ids ≠ []) (all : ∀ x, ∃ i ∈ ids, parts i x) :
    ∃ n, n+1 = ids.length * (s+1) ∧ Nonempty (Cover R n) := by
  obtain ⟨n,eq,⟨G⟩⟩ := many parts graphs ids h
  exact ⟨n,eq,⟨⟨G.left,G.right,G.root,fun x => G.fullL x (all x),G.fullR,G.step⟩⟩⟩

section FromPartialWords

variable {I E : Type} {C : Clause I O} {a : E → I → Bool}
variable (D : Cover (violates C a) s) (plan : ∀ v, Step D v)

structure Branch (I : Type) where
  mask : I → Prop
  shift : I → Bool
  bits : I → Bool

def handles (z : Branch I) (x : I → Bool) : Prop :=
  (∀ i, z.mask i → x i = z.bits i) ∧
    pass D plan (star z.mask z.shift x) D.root

/-- The numerical selection of the branches is an external premise.
    There is no restriction on the original tables. -/
theorem full (ids : List (Branch I)) (all : ∀ x, ∃ z ∈ ids, handles D plan z x) :
    ∃ n, n+1 = ids.length * (s+1) ∧
      Nonempty (Cover (violates C (id : (I → Bool) → I → Bool)) n) := by
  classical
  have h : ids ≠ [] := by
    rintro rfl
    obtain ⟨_,hz,_⟩ := all (fun _ => true)
    exact List.not_mem_nil hz
  refine assemble (handles D plan) (s := s) (fun z => ?_) ids h all
  exact localize (shifted D plan (fun x : Subtype (handles D plan z) => x.val)
    z.mask z.shift z.bits (fun x => x.property.1) (fun x => x.property.2))

#print axioms LiftLinear.full
end FromPartialWords

#print axioms LiftLinear.localize
#print axioms LiftLinear.join
#print axioms LiftLinear.assemble
end LiftLinear
