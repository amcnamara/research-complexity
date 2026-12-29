import Std

/- Sensitivity in each ordered name slot. The guard checks the dummy
   names. Its only required value follows from disjointness of addresses. -/
namespace OrderedNames

variable {I : Type} [DecidableEq I]

abbrev Word (I : Type) := I → Bool

def zero : Word I := fun _ => false

def emit (i : I) (b : Bool) : Word I := fun v => if v = i then b else false

def point (i : I) := emit i true

def witness (c i : I) (s : Word I → Word I) (test : Word I → Bool) (on : Bool) : Prop :=
  s zero = point i ∧ test zero = false ∧ test (point i) = false ∧
  test (s (point i)) = on ∧ s (point i) ≠ zero ∧ (on = true → s (point i) c ≠ point i c)

theorem valid {c i : I} {s : Word I → Word I} {test : Word I → Bool} {on : Bool}
    (h : witness c i s test on) :
    emit i (test zero) = zero ∧ s zero ≠ zero ∧ emit i (test (s zero)) = zero ∧
    (on = true → s (s zero) ≠ zero ∧ s (s zero) c ≠ s zero c) := by
  obtain ⟨h0,ht,h1,_,hn,hc⟩ := h
  have off : emit i false = zero := by funext v; simp [emit, zero]
  rw [h0,ht,h1,off]
  refine ⟨rfl, ?_, rfl, fun hon => ⟨hn,hc hon⟩⟩
  intro e
  have he := congrFun e i
  simp [point,emit,zero] at he

-- The predecessor has range contained in the source and the middle
-- point. Hence the two possible tails suffice for *all* edges.
theorem shape {c i : I} {s : Word I → Word I} {test : Word I → Bool} {on : Bool}
    (h : witness c i s test on) (x y : Word I) :
    (s x = y ∧ emit i (test y) = x) ↔
    (x = zero ∧ y = point i) ∨ (on = true ∧ x = point i ∧ y = s (point i)) := by
  obtain ⟨h0,_,h1,h2,_⟩ := h
  have off : emit i false = zero := by funext v; simp [emit, zero]
  constructor
  · rintro ⟨hs,hp⟩
    cases val : test y with
    | false =>
      rw [val,off] at hp
      exact .inl ⟨hp.symm, by rw [← hs,← hp,h0]⟩
    | true =>
      rw [val] at hp
      change point i = x at hp
      have hy : y = s (point i) := by rw [← hs,← hp]
      exact .inr ⟨by rw [← h2,← hy,val],hp.symm,hy⟩
  · rintro (⟨rfl,rfl⟩ | ⟨hon,rfl,rfl⟩)
    · exact ⟨h0,by rw [h1,off]⟩
    · exact ⟨rfl,by rw [h2,hon]; rfl⟩

def forwardP (c i j : I) (x : Word I) : Word I := fun v =>
  if v = i then (if i = c then !(x i) else true)
  else if v = c ∨ v = j then x i else false

def selected (a : I) (mask : Word I → Bool) (x : Word I) := x a && mask x

theorem changeP (c i j j' : I) (ji : j ≠ i) (ji' : j' ≠ i)
    (jc' : j' ≠ c) (jj : j' ≠ j) (mask : Word I → Bool)
    (blank : mask (forwardP c i j (point i)) = true) (on : Bool) :
    witness c i (forwardP c i j) (selected (if on then j else j') mask) on := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩
  · funext v
    simp [forwardP,zero,point,emit]
  · simp [selected,zero]
  · cases on <;> simp [selected,point,emit,ji,ji']
  · unfold selected
    rw [blank]
    cases on <;> simp [forwardP,point,emit,ji,ji',jc',jj]
  · intro h
    have he := congrFun h j
    simp [forwardP,point,emit,ji,zero] at he
  · intro _
    by_cases hc : c = i
    · subst c; simp [forwardP,point,emit]
    · simp [forwardP,point,emit,hc]

def forwardS (c i j a : I) (mask : Word I → Bool) (x : Word I) : Word I := fun v =>
  if v = i then true else if v = j then selected a mask x
  else if v = c then x i else false

theorem changeS (c i j i' : I) (ji : j ≠ i) (ci : c ≠ i)
    (ii : i' ≠ i) (mask : Word I → Bool) (blank : mask (point i) = true) (on : Bool) :
    witness c i (forwardS c i j (if on then i else i') mask) (fun y => y j) on := by
  unfold point at blank
  refine ⟨?_, rfl, ?_, ?_, ?_, ?_⟩
  · funext v
    simp [forwardS,zero,selected,point,emit]
  · simp [point,emit,ji]
  · cases on <;> simp [forwardS,ji,selected,blank,point,emit,ii]
  · intro h
    have he := congrFun h i
    simp [forwardS,zero] at he
  · intro hon
    simp [forwardS,ci,selected,blank,point,emit,hon]

#print axioms valid
#print axioms shape
#print axioms changeP
#print axioms changeS

end OrderedNames
