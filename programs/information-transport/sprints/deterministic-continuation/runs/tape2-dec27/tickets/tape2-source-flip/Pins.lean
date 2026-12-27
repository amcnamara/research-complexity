import Loss
import Saturate

/- The known substitution path now acts on a partial domain: the two
   auxiliary inputs are always free over each specified base address.
   Gates are charged in a shared DAG, including NOT. -/
namespace PartialPins
open LateBlock FeedbackSaturation

variable {α β : Type} {P : Wire α → Prop} {Q : Wire β → Prop}

/-- Supply the old inputs by signals of one common preparatory trace.
    Each old gate is charged once, even for unbounded fan-out. -/
theorem pull {xs ys} (a : β → α) (ok : Trace P xs) (start : Trace Q ys)
    (primary : ∀ v, P v → Has Q ys (v ∘ a)) :
    ∃ zs, Trace Q zs ∧ zs.length = xs.length + ys.length ∧
      ∀ v, Has P xs v → Has Q zs (v ∘ a) := by
  induction ok with
  | nil =>
    refine ⟨ys, start, by simp, ?_⟩
    rintro v (⟨i,rfl⟩ | hp | hv)
    · exact .inl ⟨i,rfl⟩
    · exact primary _ hp
    · simp at hv
  | @add xs b c o _ hb hc hu ih =>
    obtain ⟨zs,tr,len,holds⟩ := ih
    have u : o = .inv → b ∘ a = c ∘ a := fun h => by rw [hu h]
    refine ⟨_, .add tr (holds _ hb) (holds _ hc) u, by simp; omega, ?_⟩
    intro v hv
    by_cases h : v = gate o b c
    · rw [h, restrictGate]
      exact .inr (.inr (by simp))
    · apply available (holds v _)
      simpa [Has, h] using hv

def Agrees (J : α → Prop) (f g : Wire α) := ∀ x, J x → g x = f x

def Fits (P : Wire α → Prop) (J : α → Prop) (f : Wire α) (s : Nat) :=
  ∃ g n, Agrees J f g ∧ Realizes P g n ∧ n ≤ s

def Hard (P : Wire α → Prop) (J : α → Prop) (f : Wire α) (s : Nat) :=
  ∀ g, Agrees J f g → Lower P g s

/-- The original optimum need only agree on J. Mapping J into itself
    is the important condition on the input substitution. -/
theorem transform {J : α → Prop} {f f' : Wire α} {s : Nat}
    (a : α → α) (closed : ∀ x, J x → J (a x)) (out : f ∘ a = f')
    {ys} (start : Trace P ys) (size : ys.length ≤ 1)
    (primary : ∀ v, P v → Has P ys (v ∘ a)) (small : Fits P J f s) :
    Fits P J f' (s+1) := by
  obtain ⟨g,n,hg,⟨xs,tr,fin,len⟩,le⟩ := small
  obtain ⟨zs,tz,lz,all⟩ := pull a tr start primary
  refine ⟨g ∘ a,zs.length,?_,⟨zs,tz,all _ fin,rfl⟩,by omega⟩
  intro x hx
  rw [← out]
  exact hg _ (closed x hx)

variable {I : Type}
abbrev Addr (I : Type) := (I → Bool) × Bool × Bool
def A : Wire (Addr I) := fun z => z.2.1
def B : Wire (Addr I) := fun z => z.2.2
def X (i : I) : Wire (Addr I) := fun z => z.1 i
def Vars (v : Wire (Addr I)) := v = A ∨ v = B ∨ ∃ i, v = X i
def view (f : Sig I) : Wire (Addr I) := fun z => f z.1 z.2.1 z.2.2
def fiber (D : (I → Bool) → Prop) (z : Addr I) := D z.1

theorem initA : Has Vars [] (A (I := I)) := .inr (.inl (.inl rfl))
theorem initB : Has Vars [] (B (I := I)) := .inr (.inl (.inr (.inl rfl)))
theorem initX (i : I) : Has Vars [] (X i) := .inr (.inl (.inr (.inr ⟨i,rfl⟩)))

theorem port {t : List (Wire (Addr I))} (a : Addr I → Addr I)
    (data : ∀ z, (a z).1 = z.1)
    (left : Has Vars t (A ∘ a)) (right : Has Vars t (B ∘ a)) :
    ∀ v, Vars v → Has Vars t (v ∘ a) := by
  rintro v (rfl | rfl | ⟨i,rfl⟩)
  · exact left
  · exact right
  · exact .inr (.inl (.inr (.inr ⟨i,funext (fun z => congrFun (data z) i)⟩)))

/-- Every constructor of the existing substitution path has the claimed
    one-gate bound on the minimum over *all* extensions. -/
theorem unit {f g : Sig I} {D : (I → Bool) → Prop} {s : Nat}
    (st : Next f g) (small : Fits Vars (fiber D) (view f) s) :
    Fits Vars (fiber D) (view g) (s+1) := by
  cases st with
  | beginTerm =>
    let a : Addr I → Addr I := fun z => (z.1, A z || B z, B z)
    have tr : Trace Vars [gate .disj (A (I := I)) B] :=
      .add .nil initA initB (by simp)
    exact transform a (fun _ h => h) rfl tr (by simp)
      (port a (fun _ => rfl) (.inr (.inr (.head _))) (available initB _)) small
  | meet i =>
    let a : Addr I → Addr I := fun z => (z.1, A z, B z && X i z)
    have tr : Trace Vars [gate .conj B (X i)] := .add .nil initB (initX i) (by simp)
    exact transform a (fun _ h => h) rfl tr (by simp)
      (port a (fun _ => rfl) (available initA _) (.inr (.inr (.head _)))) small
  | join i =>
    let a : Addr I → Addr I := fun z => (z.1, A z, B z || X i z)
    have tr : Trace Vars [gate .disj B (X i)] := .add .nil initB (initX i) (by simp)
    exact transform a (fun _ h => h) rfl tr (by simp)
      (port a (fun _ => rfl) (available initA _) (.inr (.inr (.head _)))) small
  | flip =>
    let a : Addr I → Addr I := fun z => (z.1, A z, !(B z))
    have tr : Trace Vars [gate .inv (B (I := I)) B] := .add .nil initB initB (fun _ => rfl)
    exact transform a (fun _ h => h) rfl tr (by simp)
      (port a (fun _ => rfl) (available initA _) (.inr (.inr (.head _)))) small
  | finish =>
    let a : Addr I → Addr I := fun z => (z.1, A z, true)
    exact transform a (fun _ h => h) rfl .nil (by simp)
      (port a (fun _ => rfl) initA (.inl ⟨true,rfl⟩)) small

/-- A hard endpoint along the concrete point-addition construction
    forces exact partial cost at a protected intermediate assignment. -/
theorem attain (guard background : (I → Bool) → Bool) (D : (I → Bool) → Prop)
    (terms : List (List (I × Bool))) (s : Nat)
    (start : Fits Vars (fiber D) (view (seed guard background)) s)
    (stop : ¬ Fits Vars (fiber D)
      (view (fun x y _ => if guard x then y || dnf terms x else background x)) s) :
    ∃ f, Fixed guard background f ∧ Fits Vars (fiber D) (view f) s ∧
      Hard Vars (fiber D) (view f) s := by
  have cross : ∀ z, Path (seed guard background) z →
      ¬ Fits Vars (fiber D) (view z) s →
      ∃ f, Fixed guard background f ∧ Fits Vars (fiber D) (view f) s ∧
        Hard Vars (fiber D) (view f) s := by
    intro z p
    induction p with
    | start => exact fun h => False.elim (h start)
    | @more f g path st ih =>
      intro hard
      by_cases small : Fits Vars (fiber D) (view f) s
      · refine ⟨f, unchanged path, small, ?_⟩
        intro y agree n made
        apply Classical.byContradiction
        intro low
        have pre : Fits Vars (fiber D) (view f) n := ⟨y,n,agree,made,Nat.le_refl _⟩
        obtain ⟨z,m,hz,rz,lz⟩ := unit st pre
        exact hard ⟨z,m,hz,rz,by omega⟩
      · exact ih small
  exact cross _ (realize guard background terms) stop

/-- A chosen optimum total completion can be repeated on the two slices
    at exactly the original budget. -/
theorem repeatCompletion {J : α → Prop} {f : Wire α} {s : Nat}
    (small : Fits P J f s) (hard : Hard P J f s) :
    ∃ g, Agrees J f g ∧ Realizes P g s ∧ Realizes (raw P) (g ∘ Prod.snd) s := by
  obtain ⟨g,n,hg,r,le⟩ := small
  have eq := Nat.le_antisymm le (hard g hg n r)
  subst n
  refine ⟨g,hg,r,?_⟩
  obtain ⟨xs,tr,out,len⟩ := r
  have primary : ∀ v, P v → Has (raw P) [] (v ∘ Prod.snd) :=
    fun v hv => .inr (.inl (.inr ⟨v,hv,rfl⟩))
  obtain ⟨zs,tz,lz,all⟩ := pull Prod.snd tr .nil primary
  exact ⟨zs,tz,all _ out, by simpa [len] using lz⟩

/-- All unrestricted completions of the sparse negative certificate.
    The order of the product coordinates only identifies the new bit. -/
theorem cylinder {J : α → Prop} {f : Wire α} {s : Nat}
    (pos : 0 < s) (hard : Hard P J f s) {x : α} (hx : J x)
    (word : Wire (Bool × α)) (pins : ∀ y, J y → word (false,y) = f y)
    (flip : word (true,x) ≠ f x) : Lower (raw P) word (s+1) := by
  have low := hard (word ∘ withBit false) pins
  have nc : ¬ K (word ∘ withBit false) := by
    intro k
    have small := low 0 ⟨[],.nil,.inl k,rfl⟩
    omega
  have ne : word ∘ withBit false ≠ word ∘ withBit true :=
    fun e => flip ((congrFun e x).symm.trans (pins x hx))
  intro n made
  obtain ⟨m,proj,le⟩ := firstLoss (bitSlice P false true) made nc ne
  have := low m proj
  omega

#print axioms pull
#print axioms transform
#print axioms unit
#print axioms attain
#print axioms repeatCompletion
#print axioms cylinder

end PartialPins
