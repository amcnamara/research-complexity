import Loss

/-! Repair the string in a circuit with a positive final entry.
    The Nat-indexed vector has only its first t pins available.
    Its high indices are fixed first. The chosen witness has all
    its ones at high indices. -/
namespace Repair
open LateBlock
abbrev Bits := Nat → Bool
abbrev Full (α : Type) := Bits × α
variable {α : Type} {P : Wire α → Prop}

def Pins (P : Wire α → Prop) (t : Nat) (v : Wire (Full α)) : Prop :=
  (∃ i, i < t ∧ v = fun x => x.1 i) ∨ ∃ u, P u ∧ v = u ∘ Prod.snd

def plug (i : Nat) (b : Bool) (x : Full α) : Full α :=
  ((fun j => if j = i then b else x.1 j),x.2)

theorem pair (P : Wire α → Prop) (i : Nat) (b : Bool) :
    Slice (Pins P (i+1)) (Pins P i) (plug i b) (plug i (!b)) := by
  constructor
  rintro _ (⟨j, hj, rfl⟩ | ⟨u,hu,rfl⟩)
  · by_cases h : j = i
    · subst j
      have a : K ((fun x : Full α => x.1 i) ∘ plug i b) := ⟨b, by ext; simp [plug]⟩
      have c : K ((fun x : Full α => x.1 i) ∘ plug i (!b)) := ⟨!b, by ext; simp [plug]⟩
      exact ⟨.inl a,.inl c,fun _ => ⟨a,c⟩⟩
    · have eq (d : Bool) : (fun x : Full α => x.1 j) ∘ plug i d = fun x => x.1 j :=
        by ext; simp [plug,h]
      rw [eq,eq]
      have avail : Pins P i (fun x => x.1 j) := .inl ⟨j,by omega,rfl⟩
      exact ⟨.inr (.inl avail),.inr (.inl avail),fun no => False.elim (no rfl)⟩
  · have avail : Pins P i (u ∘ Prod.snd) := .inr ⟨u,hu,rfl⟩
    exact ⟨.inr (.inl avail),.inr (.inl avail),fun no => False.elim (no rfl)⟩

def stage (e : Bits) (i : Nat) (F : Wire (Full α)) : Wire (Full α) :=
  fun x => F ((fun j => if j < i then x.1 j else e j),x.2)

theorem descend (e : Bits) (i : Nat) (F : Wire (Full α)) :
    stage e (i+1) F ∘ plug i (e i) = stage e i F := by
  funext x
  unfold stage plug
  simp only [Function.comp_apply]
  congr 2
  funext j
  by_cases t : j = i
  · simp [t]
  · simp [t, show (j < i+1) = (j < i) by simp only [Nat.lt_succ_iff]; exact propext (by omega)]

/-- Set e's one-bits by the payload discrepancy. A zero-bit instead
    has a final witness for which changing only this zero loses its one. -/
theorem changing {e : Bits} {i : Nat} {F : Wire (Full α)}
    (ordered : e i = true → ∀ j, i < j → e j = true)
    (bad : ∃ v, F (fun _ => true,v) ≠ F (plug i false (fun _ => true,v)))
    (peak : e i = false → ∃ u, F (e,u) ≠ F (plug i true (e,u))) :
    stage e (i+1) F ∘ plug i (e i) ≠ stage e (i+1) F ∘ plug i (!(e i)) := by
  cases h : e i with
  | true =>
    obtain ⟨v,ne⟩ := bad
    have aux (b : Bool) :
        stage e (i+1) F (plug i b (fun _ => true,v)) =
        F (plug i b (fun _ => true,v)) := by
      unfold stage plug
      congr 2
      funext j
      by_cases le : j < i+1
      · simp [le]
      · simp [le, ordered h j (by omega), show j ≠ i by omega]
    intro same
    have eq := congrFun same (fun _ => true,v)
    simp only [Function.comp_apply,aux,Bool.not_true] at eq
    have full : plug i true (fun _ => true,v) = (fun _ => true,v) := by
      simp [plug]
    rw [full] at eq
    exact ne eq
  | false =>
    obtain ⟨u,ne⟩ := peak h
    have aux (b : Bool) :
        stage e (i+1) F (plug i b (e,u)) = F (plug i b (e,u)) := by
      unfold stage plug
      congr 2
      funext j
      by_cases le : j < i+1
      · simp [le]
      · simp [le,show j ≠ i by omega]
    intro same
    have eq := congrFun same (e,u)
    simp only [Function.comp_apply,aux,Bool.not_false] at eq
    have zero : plug i false (e,u) = (e,u) := by
      unfold plug
      congr 1
      funext j
      by_cases t : j = i <;> simp [t,h]
    rw [zero] at eq
    exact ne eq

/-- A fixed marker and a fixed earlier zero keep every slice nonconstant. -/
theorem restore {F : Wire (Full α)} {e : Bits} {t n : Nat}
    (tr : Realizes (Pins P (t+1)) (stage e (t+1) F) n)
    (nc : ∀ i, ¬ K (stage e i F))
    (ordered : ∀ i, e i = true → ∀ j, i < j → e j = true)
    (bad : ∀ i, i < t+1 → ∃ v, F (fun _ => true,v) ≠ F (plug i false (fun _ => true,v)))
    (peak : ∀ i, i < t+1 → e i = false → ∃ u, F (e,u) ≠ F (plug i true (e,u))) :
    ∃ m, Realizes (Pins P 1) (stage e 1 F) m ∧ m+t ≤ n := by
  induction t generalizing n with
  | zero => exact ⟨n,tr,by omega⟩
  | succ i ih =>
    have ne := changing (ordered (i+1)) (bad (i+1) (by omega)) (peak (i+1) (by omega))
    have nk : ¬ K (stage e (i+1+1) F ∘ plug (i+1) (e (i+1))) := by
      rw [descend]
      exact nc _
    obtain ⟨m,made,le⟩ := firstLoss (pair P (i+1) (e (i+1))) tr nk ne
    rw [descend] at made
    obtain ⟨r,ok,cost⟩ := ih made (fun j hj => bad j (by omega)) (fun j hj => peak j (by omega))
    exact ⟨r,ok,by omega⟩

def closePin (e : Bits) (y : Wire α) (x : α) : Full α :=
  ((fun _ => y x && e 0),x)

/-- If all bits are one, use the primary y as the final pin. Otherwise
    the low bit is zero and may be tied off. Neither costs a gate. -/
theorem rewire {e : Bits} {y : Wire α} (hy : P y) {n} {f : Wire (Full α)}
    (made : Realizes (Pins P 1) f n) :
    ∃ m, Realizes P (f ∘ closePin e y) m ∧ m ≤ n := by
  have sub : Slice (Pins P 1) P (closePin e y) (closePin e y) := by
    constructor
    intro v hv
    have av : Has P [] (v ∘ closePin e y) := by
      rcases hv with ⟨j,_,rfl⟩ | ⟨u,hu,rfl⟩
      · cases h : e 0
        · exact .inl ⟨false,by ext; simp [closePin,h]⟩
        · have eq : (fun x : Full α => x.1 j) ∘ closePin e y = y := by
            ext; simp [closePin,h]
          rw [eq]
          exact .inr (.inl hy)
      · exact .inr (.inl hu)
    exact ⟨av,av,fun no => False.elim (no rfl)⟩
  obtain ⟨xs,ok,out,rfl⟩ := made
  obtain ⟨ys,_,l,_,tr,_,len,_,all⟩ := project sub ok
  exact ⟨_,⟨ys,tr,(all f out).1,rfl⟩,by omega⟩

theorem values {F : Wire (Full α)} {e : Bits} {y : Wire α} {x : α}
    (B : Wire α) (off : y x = false → ∀ u, u 0 = false → F (u,x) = B x) :
    (stage e 1 F ∘ closePin e y) x = if y x then F (e,x) else B x := by
  cases h : y x with
  | false =>
    simp only [h, Bool.false_eq_true, if_false]
    exact off h _ (by simp [closePin,h])
  | true =>
    simp only [h, if_true, Function.comp_apply, stage, closePin, Bool.true_and]
    congr 2
    funext j
    cases j <;> simp

#print axioms pair
#print axioms descend
#print axioms changing
#print axioms restore
#print axioms rewire
#print axioms values
end Repair

namespace Payload
/-- z is the leading 111 test. x tests the selected coordinates and
    e tests the spare and r coordinates together. -/
def word (b y z x e mask : Bool) : Bool :=
  (b && x) && !( !y && z && e && mask )

theorem earlier {b y z x e mask : Bool}
    (prior : ¬ (y = false ∧ z = true ∧ b = true ∧ x = true ∧ e = true)) :
    word b y z x e mask = (b && x) := by
  cases b <;> cases y <;> cases z <;> cases x <;> cases e <;> simp_all [word]

theorem fullBlock (m : Bool) :
    word true false true true true m = (!m) := by simp [word]

theorem price {n c h k s : Nat} (saved : n+h ≤ c)
    (fit : 2*s+2*k+12 ≤ h) :
    n+2*k+2*s+(2*k+7)+2+2+2 ≤ c+2*k+1 := by omega

theorem mapPrice {n S k : Nat} (saved : n+(2*k+1) ≤ S) :
    n+2*(k-1)+3 ≤ S ∨ k = 0 := by omega

#print axioms earlier
#print axioms fullBlock
#print axioms price
#print axioms mapPrice
end Payload
