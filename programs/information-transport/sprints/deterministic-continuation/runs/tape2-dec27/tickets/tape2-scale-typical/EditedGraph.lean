import Loss

/-! Exact two-way normalization of ordinary gates and groups of changed
    pins. A wire records its ordinary and changed values together. Each
    auxiliary signal is available with unlimited fan-out but may refer
    only to an ordinary source, never to another auxiliary signal. -/
namespace PinCost
open LateBlock
variable {α : Type}
abbrev W (α : Type) := Wire (Bool × α)
def y : W α := Prod.fst
def plus (P : W α → Prop) (v : W α) := P v ∨ v = y

inductive Change where
  | high | release | negate

def change (m : Change) (a : W α) : W α :=
  match m with
  | .high => fun x => a x || x.1
  | .release => fun x => a x && x.1
  | .negate => fun x => !x.1

def Read (P : W α → Prop) (xs zs : List (W α)) (a : W α) :=
  Has P xs a ∨ a ∈ zs

inductive Diagram (P : W α → Prop) : List (W α) → List (W α) → Prop where
  | nil : Diagram P [] []
  | ordinary {xs zs a b o} : Diagram P xs zs → Read P xs zs a →
      Read P xs zs b → (o = .inv → a = b) → Diagram P (gate o a b :: xs) zs
  | group {xs zs a} (m : Change) : Diagram P xs zs → Has P xs a →
      Diagram P xs (change m a :: zs)

variable {P : W α → Prop} {xs zs : List (W α)} {a b : W α}

theorem keepOrdinary (h : Read P xs zs a) (v : W α) :
    Read P (v::xs) zs a :=
  h.imp_left (fun ha => available ha v)

theorem keepGroup (h : Read P xs zs a) (v : W α) :
    Read P xs (v::zs) a :=
  h.imp_right (List.mem_cons_of_mem _)

theorem con (i : Bool) : Has P xs (fun _ => i) := .inl ⟨i,rfl⟩

/-- Each auxiliary source resolves to a single ordinary source on
    either side. No bound is placed on the number of later uses. -/
theorem resolveGroup (d : Diagram P xs zs) (i : Bool) :
    ∀ v ∈ zs, ∃ w, Has P xs w ∧ ∀ t, v (i,t) = w (i,t) := by
  induction d with
  | nil => simp
  | ordinary _ _ _ _ ih =>
    intro v hv
    obtain ⟨w,h,eq⟩ := ih v hv
    exact ⟨w,available h _,eq⟩
  | @group xs zs v m _ hv ih =>
    intro w hw
    rcases List.mem_cons.mp hw with rfl | old
    · cases m <;> cases i
      · exact ⟨v,hv,by simp [change]⟩
      · exact ⟨_,con true,by simp [change]⟩
      · exact ⟨_,con false,by simp [change]⟩
      · exact ⟨v,hv,by simp [change]⟩
      · exact ⟨_,con true,by simp [change]⟩
      · exact ⟨_,con false,by simp [change]⟩
    · exact ih _ old

def Have (P : W α → Prop) (xs zs : List (W α)) (v : W α) :=
  v = y ∨ Read P xs zs v

theorem resolve (d : Diagram P xs zs) (hv : Have P xs zs a) (i : Bool) :
    ∃ w, Has P xs w ∧ ∀ t, a (i,t) = w (i,t) := by
  rcases hv with rfl | h | h
  · exact ⟨_,con i,fun _ => rfl⟩
  · exact ⟨_,h,fun _ => rfl⟩
  · exact resolveGroup d i _ h

theorem direct (d : Diagram P xs zs) (hb : Have P xs zs b) (o : Op) :
    ∃ m w, Has P xs w ∧ gate o y b = change m w := by
  cases o with
  | conj =>
    obtain ⟨w,hw,eq⟩ := resolve d hb true
    refine ⟨.release,w,hw,?_⟩
    funext ⟨i,t⟩
    cases i <;> simp [gate,change,y,eq]
  | disj =>
    obtain ⟨w,hw,eq⟩ := resolve d hb false
    refine ⟨.high,w,hw,?_⟩
    funext ⟨i,t⟩
    cases i <;> simp [gate,change,y,eq]
  | inv => exact ⟨.negate,_,con false,rfl⟩

theorem step (d : Diagram P xs zs) (ha : Have P xs zs a) (hb : Have P xs zs b)
    (o : Op) (unary : o = .inv → a = b) :
    ∃ l r, Diagram P l r ∧ Read P l r (gate o a b) ∧
      (∀ v, Have P xs zs v → Have P l r v) ∧
      l.length+r.length = xs.length+zs.length+1 := by
  by_cases touches : a = y ∨ b = y
  · have found : ∃ m w, Has P xs w ∧ gate o a b = change m w := by
      rcases touches with rfl | rfl
      · exact direct d hb o
      · have eq : gate o a y = gate o y a := by
          cases o with
          | inv => rw [unary rfl]
          | conj | disj => funext x; simp [gate,Bool.and_comm,Bool.or_comm]
        rw [eq]
        exact direct d ha o
    obtain ⟨m,w,hw,eq⟩ := found
    refine ⟨_,_,.group m d hw,?_,fun _ h => h.imp_right (fun z => keepGroup z _),?_⟩
    · rw [eq]
      exact .inr (List.mem_cons_self ..)
    · simp [Nat.add_assoc]
  · have ta := ha.resolve_left (fun e => touches (.inl e))
    have tb := hb.resolve_left (fun e => touches (.inr e))
    refine ⟨_,_,.ordinary d ta tb unary,.inl (.inr (.inr (List.mem_cons_self ..))),
      fun _ h => h.imp_right (fun z => keepOrdinary z _),?_⟩
    simp only [List.length_cons]
    omega

theorem normalize {us : List (W α)} (tr : Trace (plus P) us) :
    ∃ l r, Diagram P l r ∧ (∀ v, Has (plus P) us v → Have P l r v) ∧
      l.length+r.length = us.length := by
  induction tr with
  | nil =>
    refine ⟨_,_,.nil,?_,rfl⟩
    intro v h
    rcases h with k | (p|e) | no
    · exact .inr (.inl (.inl k))
    · exact .inr (.inl (.inr (.inl p)))
    · exact .inl e
    · simp at no
  | @add us a b o _ ha hb unary ih =>
    obtain ⟨xs,zs,d,get,len⟩ := ih
    obtain ⟨l,r,t,out,prev,size⟩ := step d (get a ha) (get b hb) o unary
    refine ⟨l,r,t,?_,by simp [size,len]⟩
    intro v hv
    rcases hv with k | p | h
    · exact prev v (get _ (.inl k))
    · exact prev v (get _ (.inr (.inl p)))
    · rcases List.mem_cons.mp h with rfl | old
      · exact .inr out
      · exact prev _ (get _ (.inr (.inr old)))

theorem compile (d : Diagram P xs zs) :
    ∃ us, Trace (plus P) us ∧ (∀ v, Read P xs zs v → Has (plus P) us v) ∧
      us.length = xs.length+zs.length := by
  induction d with
  | nil =>
    refine ⟨_,.nil,?_,rfl⟩
    intro v h
    rcases h with (k | p | no) | no
    · exact .inl k
    · exact .inr (.inl (.inl p))
    · simp at no
    · simp at no
  | @ordinary xs zs a b o _ ha hb unary ih =>
    obtain ⟨us,tr,get,len⟩ := ih
    refine ⟨_,.add tr (get a ha) (get b hb) unary,?_,?_⟩
    · intro v hv
      rcases hv with (k | p | h) | h
      · exact .inl k
      · exact .inr (.inl (.inl p))
      · rcases List.mem_cons.mp h with rfl | old
        · exact .inr (.inr (List.mem_cons_self ..))
        · exact available (get _ (.inl (.inr (.inr old)))) _
      · exact available (get _ (.inr h)) _
    · simp only [List.length_cons]
      omega
  | @group xs zs a m _ h ih =>
    obtain ⟨us,tr,get,len⟩ := ih
    have ua := get a (.inl h)
    have uy : Has (plus P) us y := .inr (.inl (.inr rfl))
    have t : Trace (plus P) (change m a :: us) := by
      cases m with
      | high => exact .add (o := .disj) tr ua uy (by simp)
      | release => exact .add (o := .conj) tr ua uy (by simp)
      | negate => exact .add (o := .inv) tr uy uy (fun _ => rfl)
    refine ⟨_,t,?_,by simp [len,Nat.add_assoc]⟩
    intro v hv
    rcases hv with old | h
    · exact available (get _ (.inl old)) _
    · rcases List.mem_cons.mp h with rfl | old
      · exact .inr (.inr (List.mem_cons_self ..))
      · exact available (get _ (.inr old)) _

theorem price {n : Nat} (different : a ≠ y) :
    Realizes (plus P) a n ↔
      ∃ xs zs, Diagram P xs zs ∧ Read P xs zs a ∧ xs.length+zs.length = n := by
  constructor
  · rintro ⟨us,tr,out,len⟩
    obtain ⟨xs,zs,d,get,size⟩ := normalize tr
    exact ⟨xs,zs,d,(get _ out).resolve_left different,size.trans len⟩
  · rintro ⟨xs,zs,d,out,len⟩
    obtain ⟨us,tr,get,size⟩ := compile d
    exact ⟨us,tr,get _ out,size.trans len⟩

def rest (v : W α) : Wire α := fun t => v (false,t)
def original (P : W α → Prop) (v : Wire α) := ∃ w, P w ∧ v = rest w

theorem kept (h : Has P xs a) : Has (original P) (xs.map rest) (rest a) := by
  rcases h with ⟨i,rfl⟩ | p | m
  · exact .inl ⟨i,rfl⟩
  · exact .inr (.inl ⟨_,p,rfl⟩)
  · exact .inr (.inr (List.mem_map_of_mem m))

theorem resting (d : Diagram P xs zs) (h : Read P xs zs a) :
    Has (original P) (xs.map rest) (rest a) := by
  obtain ⟨w,hw,eq⟩ := resolve d (.inr h) false
  have same : rest a = rest w := funext eq
  rw [same]
  exact kept hw

theorem ordinaryTrace (d : Diagram P xs zs) : Trace (original P) (xs.map rest) := by
  induction d with
  | nil => exact .nil
  | group _ _ _ ih => exact ih
  | @ordinary xs zs a b o dd ha hb unary ih =>
    have law : rest (gate o a b) = gate o (rest a) (rest b) := by cases o <;> rfl
    rw [List.map_cons,law]
    exact .add ih (resting dd ha) (resting dd hb)
      (fun e => congrArg rest (unary e))

theorem baseCost (d : Diagram P xs zs) (h : Read P xs zs a) :
    Realizes (original P) (rest a) xs.length :=
  ⟨_,ordinaryTrace d,resting d h, List.length_map rest⟩

#print axioms PinCost.resolveGroup
#print axioms PinCost.normalize
#print axioms PinCost.compile
#print axioms PinCost.price
#print axioms PinCost.baseCost
end PinCost
