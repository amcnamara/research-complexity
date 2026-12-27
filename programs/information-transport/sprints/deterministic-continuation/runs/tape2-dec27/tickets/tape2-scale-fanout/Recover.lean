import Marked

/-! A successful clamp on part of a wire's uses allows the original
    restriction to be rebuilt with ALL of its reader gates removed. -/
namespace Recover
open Guarded LateBlock

variable {α : Type} {v u : Values α} {inputs : List Nat} {xs : List Node}
    {P : Wire α → Prop} {w out c : Nat} {b : Bool}

/-- A pin is unchanged or forced to the specified constant. -/
def feeds (eligible : Nat → Prop) (force : Nat → Bool) (u : Values α)
    (i : Nat) (p : Wire α) : Prop :=
  p = u i ∨ (eligible i ∧ p = fun _ => force i)

def PartialEdit (eligible : Nat → Prop) (force : Nat → Bool) (v u : Values α)
    (inputs : List Nat) (xs : List Node) :=
  (∀ i ∈ inputs, u i = v i) ∧
    ∀ g ∈ xs, ∃ a b, feeds eligible force u g.a a ∧ feeds eligible force u g.b b ∧
      u g.name = gate g.op a b

theorem unchanged {eligible : Nat → Prop} {force : Nat → Bool}
    (ok : Ordered v inputs xs) (edit : PartialEdit eligible force v u inputs xs)
    (x : α) (h : ∀ i, eligible i → v i x = force i) :
    ∀ i ∈ ids inputs xs, u i x = v i x := by
  induction ok with
  | nil =>
    intro i mem
    rw [edit.1 i (by simpa [ids] using mem)]
  | @add xs g _ ha hb _ eq ih =>
    have old := ih ⟨edit.1, fun g mem => edit.2 g (by simp [mem])⟩
    have pin (i : Nat) (p : Wire α) (hi : i ∈ ids inputs xs)
        (given : feeds eligible force u i p) : p x = v i x := by
      rcases given with same | ⟨legal, forced⟩
      · rw [same, old i hi]
      · rw [forced, h i legal]
    intro i mem
    change i ∈ g.name :: ids inputs xs at mem
    rcases List.mem_cons.mp mem with rfl|tail
    · obtain ⟨a,d,fa,fd,step⟩ := edit.2 g (by simp)
      rw [step,eq]
      cases g.op <;> simp [gate,pin _ _ ha fa,pin _ _ hb fd]
    · exact old _ tail

theorem noJoint {j : Nat} (ok : Ordered v inputs xs)
    (edit : PartialEdit (fun i => i = w ∨ i = j) (fun _ => b) v u inputs xs)
    (ho : out ∈ ids inputs xs) (zero : ∀ x, u out x = false)
    (x : α) (hit : v w x = b) (hit' : v j x = b) : v out x = false := by
  have e := unchanged ok edit x (by
    intro i h
    rcases h with rfl | rfl
    · exact hit
    · exact hit') out ho
  exact e.symm.trans (zero x)

def reader (w : Nat) (g : Node) := g.a == w || g.b == w

def detachPin (w : Nat) (e : Bool) (r : Values α) (i : Nat) : Wire α :=
  if i = w then fun _ => e else r i

/-- Members of the restricted trace agree with the old values before
    the source has been reached, on the source itself, and on all inputs
    where the source already takes the detached value. -/
def Kept (P : Wire α → Prop) (v r : Values α) (w : Nat) (e : Bool)
    (names : List Nat) (ys : List (Wire α)) :=
  ∀ i ∈ names, Has P ys (r i) ∧
    ((i = w ∨ w ∉ names) → r i = v i) ∧
    ∀ x, v w x = e → r i x = v i x

theorem detach (ok : Ordered v inputs xs) (fresh : (ids inputs xs).Nodup)
    (prim : ∀ i ∈ inputs, Has P [] (v i)) (w : Nat) (e : Bool) :
    ∃ ys r, Trace P ys ∧ Kept P v r w e (ids inputs xs) ys ∧
      ys.length + xs.countP (reader w) ≤ xs.length := by
  induction ok with
  | nil =>
    refine ⟨[],v,.nil,?_,by simp⟩
    intro i mem
    exact ⟨prim i (by simpa [ids] using mem), fun _ => rfl, fun _ _ => rfl⟩
  | @add xs g _ ha hb unary eq ih =>
    change (g.name :: ids inputs xs).Nodup at fresh
    obtain ⟨new,dist⟩ := List.nodup_cons.mp fresh
    obtain ⟨ys,r,tr,kept,size⟩ := ih dist
    have pin (i : Nat) (h : i ∈ ids inputs xs) :
        Has P ys (detachPin w e r i) ∧
        (w ∉ ids inputs xs → detachPin w e r i = v i) ∧
        ∀ x, v w x = e → detachPin w e r i x = v i x := by
      by_cases hi : i = w
      · subst i
        simp only [detachPin,if_true]
        exact ⟨.inl ⟨e,rfl⟩,fun a => (a h).elim,fun _ hx => hx.symm⟩
      · simp only [detachPin,hi,if_false]
        exact ⟨(kept i h).1, fun a => (kept i h).2.1 (.inr a), (kept i h).2.2⟩
    obtain ⟨pa,ea,ax⟩ := pin _ ha
    obtain ⟨pb,eb,bx⟩ := pin _ hb
    obtain ⟨zs,tz,rz,old,nz⟩ :=
      extend (o := g.op) tr pa pb (fun h => by rw [unary h])
    let t := gate g.op (detachPin w e r g.a) (detachPin w e r g.b)
    let r' : Values α := fun i => if i = g.name then t else r i
    refine ⟨zs,r',tz,?_,?_⟩
    · intro i mem
      change i ∈ g.name :: ids inputs xs at mem
      change Has P zs (r' i) ∧ ((i = w ∨ w ∉ g.name :: ids inputs xs) → _) ∧ _
      rcases List.mem_cons.mp mem with rfl|tail
      · simp only [r',if_true]
        refine ⟨rz,?_,?_⟩
        · intro same
          have unused : w ∉ ids inputs xs := by
            rcases same with h|h
            · rwa [← h]
            · exact fun hm => h (by simp [hm])
          unfold t
          rw [ea unused,eb unused,eq]
        · intro x hx
          unfold t
          rw [eq]
          cases g.op <;> simp [gate,ax x hx,bx x hx]
      · have diff : i ≠ g.name := by rintro rfl; contradiction
        simp only [r',diff,if_false]
        exact ⟨old _ (kept i tail).1,fun h => (kept i tail).2.1
          (h.imp_right (fun hn hm => hn (List.mem_cons_of_mem _ hm))), (kept i tail).2.2⟩
    · have loss : reader w g = true →
          skip (detachPin w e r g.a) (detachPin w e r g.b) = 1 := by
        intro hit
        simp [reader] at hit
        apply skipK
        rcases hit with ha'|hb'
        · left; exact ⟨e,by simp [detachPin,ha']⟩
        · right; exact ⟨e,by simp [detachPin,hb']⟩
      simp only [List.length_cons,List.countP_cons]
      split <;> first | omega | (specialize loss (by assumption); omega)

theorem mask {ys : List (Wire α)} {a f g : Wire α}
    (tr : Trace P ys) (ha : Has P ys a) (hf : Has P ys f)
    (hit : ∀ x, a x = b → g x = false)
    (rest : ∀ x, a x = (!b) → f x = g x) :
    Realizes P g (ys.length + 1 + b.toNat) := by
  cases b
  · have eq : g = gate .conj a f := by
      funext x
      cases h : a x
      · simp [gate,h,hit x h]
      · simp [gate,h,rest x h]
    rw [eq]
    exact ⟨_,Trace.add (o := .conj) tr ha hf (by simp),.inr (.inr (by simp)),by simp⟩
  · have eq : g = gate .conj (gate .inv a a) f := by
      funext x
      cases h : a x
      · simp [gate,h,rest x h]
      · simp [gate,h,hit x h]
    rw [eq]
    have step : Trace P (gate .inv a a :: ys) := .add tr ha ha (fun _ => rfl)
    have n : Has P (gate .inv a a :: ys) (gate .inv a a) := .inr (.inr (by simp))
    exact ⟨_,Trace.add (o := .conj) step n (available hf _) (by simp),.inr (.inr (by simp)),by simp⟩

theorem singleSource (ok : Ordered v inputs xs) (fresh : (ids inputs xs).Nodup)
    (prim : ∀ i ∈ inputs, Has P [] (v i)) (hw : w ∈ ids inputs xs)
    (ho : out ∈ ids inputs xs)
    (edit : PartialEdit (fun i => i = w) (fun _ => b) v u inputs xs)
    (zero : ∀ x, u out x = false) (lower : Lower P (v out) c) :
    c + xs.countP (reader w) ≤ xs.length + 1 + b.toNat := by
  have hit (x : α) (h : v w x = b) : v out x = false := by
    have e := unchanged ok edit x (fun i hi => by rw [hi,h]) out ho
    exact e.symm.trans (zero x)
  obtain ⟨ys,r,tr,kept,cost⟩ := detach ok fresh prim w (!b)
  have signal := (kept w hw).1
  rw [(kept w hw).2.1 (.inl rfl)] at signal
  have price := lower _ (mask tr signal (kept out ho).1 hit (kept out ho).2.2)
  omega

#print axioms Recover.unchanged
#print axioms Recover.noJoint
#print axioms Recover.detach
#print axioms Recover.singleSource
end Recover
