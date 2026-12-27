import Axes

/-! A simultaneous restriction in a shared AND/OR/NOT trace.
    At the corner w = y = 0 an AND reader of either raw bit becomes zero.
    Propagation of the two observed dependencies costs two further,
    distinct gates, regardless of the number of outgoing pins. -/
namespace Switch
open LateBlock

variable {α : Type}
abbrev Pair (α : Type) := Bool × Bool × α
def w : Wire (Pair α) := Prod.fst
def y : Wire (Pair α) := fun p => p.2.1
def face (x : α) : Pair α := (false,false,x)
def z0 (a : Wire (Pair α)) := ∀ i x, a (i,false,x) = false
def flat (a : Wire (Pair α)) := K (a ∘ face)
def dw (u : α) (a : Wire (Pair α)) := a (false,false,u) ≠ a (true,false,u)
def dy (v : α) (a : Wire (Pair α)) := a (true,false,v) ≠ a (true,true,v)

variable {a b z : Wire (Pair α)} {u v : α} {o : Op}

theorem deadFlat (h : z0 a) : flat a :=
  ⟨false, funext (fun t => h false t)⟩

theorem visible (d : dw u a) : ¬z0 a :=
  fun h => d ((h false u).trans (h true u).symm)

theorem dep {β : Type} {s t : β} {a b : Wire β}
    (d : gate o a b s ≠ gate o a b t) : a s ≠ a t ∨ b s ≠ b t := by
  by_cases h : a s = a t
  · exact .inr (fun k => d (by cases o <;> simp [gate,h,k]))
  exact .inl h

def pin (i a b : Wire (Pair α)) := a = i ∨ b = i
def guarded (o : Op) (a b : Wire (Pair α)) :=
  pin w a b ∨ pin y a b → o = .conj

theorem wZero (g : guarded o a b) (p : pin w a b) : flat (gate o a b) := by
  rw [g (.inl p)]
  refine ⟨false, funext (fun t => ?_)⟩
  rcases p with rfl | rfl <;> simp [gate,w,face]

theorem yZero (g : guarded o a b) (p : pin y a b) : z0 (gate o a b) := by
  rw [g (.inr p)]
  intro i t
  rcases p with rfl | rfl <;> simp [gate,y]

def startW (u : α) (a b z : Wire (Pair α)) := pin w a b ∧ dw u z
def startY (v : α) (a b z : Wire (Pair α)) := pin y a b ∧ dy v z
def exitW (u : α) (a b z : Wire (Pair α)) :=
  ¬flat z ∧ ((flat a ∧ dw u a) ∨ (flat b ∧ dw u b))
def exitY (v : α) (a b z : Wire (Pair α)) :=
  ¬z0 z ∧ ((z0 a ∧ dy v a) ∨ (z0 b ∧ dy v b))

theorem bothFlat (ha : flat a) (hb : flat b) : flat (gate o a b) := by
  unfold flat
  rw [restrictGate]
  obtain ⟨i,ia⟩ := ha
  obtain ⟨j,jb⟩ := hb
  rw [ia,jb]
  cases o <;> exact ⟨_,rfl⟩

theorem separate (h : exitW u a b (gate o a b)) (k : exitY v a b (gate o a b)) :
    False := by
  rcases h with ⟨nf,⟨fa,da⟩ | ⟨fb,db⟩⟩ <;>
    rcases k.2 with ⟨sa,_⟩ | ⟨sb,_⟩
  · exact visible da sa
  · exact nf (bothFlat fa (deadFlat sb))
  · exact nf (bothFlat (deadFlat sa) fb)
  · exact visible db sb

theorem avoid (g : guarded o a b) (p : pin w a b)
    (h : exitY v a b (gate o a b)) : False := by
  rw [g (.inl p)] at h
  apply h.1
  intro i t
  rcases h.2 with ⟨e,_⟩ | ⟨e,_⟩ <;> simp [gate,e i t]

open Classical in
noncomputable def bill (p : Prop) : Nat := if p then 1 else 0

theorem paid {p : Prop} (h : p) : 1 ≤ bill p := by
  classical
  simp [bill,h]

theorem single {p q r s : Prop} {k : Nat}
    (any : p ∨ q ∨ r ∨ s → k = 1)
    (pq : p → q → False) (pr : p → r → False) (ps : p → s → False)
    (qr : q → r → False) (qs : q → s → False) (rs : r → s → False) :
    bill p + bill q + bill r + bill s ≤ k := by
  classical
  unfold bill
  by_cases hp : p
  · simp [hp, show ¬q from pq hp, show ¬r from pr hp, show ¬s from ps hp, any (.inl hp)]
  by_cases hq : q
  · simp [hp, hq, show ¬r from qr hq, show ¬s from qs hq, any (.inr (.inl hq))]
  by_cases hr : r
  · simp [hp, hq, hr, show ¬s from rs hr, any (.inr (.inr (.inl hr)))]
  by_cases hs : s
  · simp [hp, hq, hr, hs, any (.inr (.inr (.inr hs)))]
  simp [hp,hq,hr,hs]

theorem budget (g : guarded o a b) (u v : α) :
    bill (startW u a b (gate o a b)) + bill (startY v a b (gate o a b)) +
      bill (exitW u a b (gate o a b)) + bill (exitY v a b (gate o a b))
        ≤ skip (a ∘ face) (b ∘ face) := by
  refine single ?_ (fun h k => visible h.2 (yZero g k.1))
    (fun h k => k.1 (wZero g h.1)) (fun h => avoid g h.1)
    (fun h k => k.1 (deadFlat (yZero g h.1))) (fun h k => k.1 (yZero g h.1))
    separate
  intro e
  apply skipK
  rcases e with ⟨p,_⟩ | ⟨p,_⟩ | ⟨_,⟨f,_⟩ | ⟨f,_⟩⟩ | ⟨_,⟨d,_⟩ | ⟨d,_⟩⟩
  · rcases p with rfl | rfl
    · exact .inl ⟨false,rfl⟩
    · exact .inr ⟨false,rfl⟩
  · rcases p with rfl | rfl
    · exact .inl ⟨false,rfl⟩
    · exact .inr ⟨false,rfl⟩
  · exact .inl f
  · exact .inr f
  · exact .inl (deadFlat d)
  · exact .inr (deadFlat d)
/-- Keep four accounts on the same trace. An unpaid first dependency
    can only be the raw bit itself. -/
def holds (u v : α) (i j k l : Nat) (a : Wire (Pair α)) :=
  (dw u a → (a = w ∨ 1 ≤ i) ∧ (¬flat a → 1 ≤ k)) ∧
  (dy v a → (a = y ∨ 1 ≤ j) ∧ (¬z0 a → 1 ≤ l))

variable {i j k l : Nat}

theorem keep (h : holds u v i j k l a) (r s t d : Nat) :
    holds u v (i+r) (j+s) (k+t) (l+d) a := by
  constructor
  · intro e
    exact ⟨(h.1 e).1.imp_right (by omega), fun f => by have := (h.1 e).2 f; omega⟩
  · intro e
    exact ⟨(h.2 e).1.imp_right (by omega), fun f => by have := (h.2 e).2 f; omega⟩

theorem update (ha : holds u v i j k l a) (hb : holds u v i j k l b) :
    holds u v (i+bill (startW u a b (gate o a b))) (j+bill (startY v a b (gate o a b)))
      (k+bill (exitW u a b (gate o a b))) (l+bill (exitY v a b (gate o a b)))
      (gate o a b) := by
  constructor
  · intro d
    have h : dw u a ∨ dw u b := dep d
    constructor
    · right
      by_cases e : pin w a b
      · have := paid (p := startW u a b (gate o a b)) ⟨e,d⟩
        omega
      rcases h with da | db
      · have := (ha.1 da).1.resolve_left (fun eq => e (.inl eq))
        omega
      · have := (hb.1 db).1.resolve_left (fun eq => e (.inr eq))
        omega
    · intro nf
      by_cases e : (flat a ∧ dw u a) ∨ (flat b ∧ dw u b)
      · have := paid (p := exitW u a b (gate o a b)) ⟨nf,e⟩
        omega
      rcases h with da | db
      · have := (ha.1 da).2 (fun eq => e (.inl ⟨eq,da⟩))
        omega
      · have := (hb.1 db).2 (fun eq => e (.inr ⟨eq,db⟩))
        omega
  · intro d
    have h : dy v a ∨ dy v b := dep d
    constructor
    · right
      by_cases e : pin y a b
      · have := paid (p := startY v a b (gate o a b)) ⟨e,d⟩
        omega
      rcases h with da | db
      · have := (ha.2 da).1.resolve_left (fun eq => e (.inl eq))
        omega
      · have := (hb.2 db).1.resolve_left (fun eq => e (.inr eq))
        omega
    · intro nf
      by_cases e : (z0 a ∧ dy v a) ∨ (z0 b ∧ dy v b)
      · have := paid (p := exitY v a b (gate o a b)) ⟨nf,e⟩
        omega
      rcases h with da | db
      · have := (ha.2 da).2 (fun eq => e (.inl ⟨eq,da⟩))
        omega
      · have := (hb.2 db).2 (fun eq => e (.inr ⟨eq,db⟩))
        omega

/-- A gate trace in which every pin carrying the raw signal w or y
    belongs to an AND. Equal Boolean functions count as equal signals. -/
inductive Restricted (P : Wire α → Prop) : List (Wire (Pair α)) → Prop where
  | nil : Restricted P []
  | add {xs a b o} : Restricted P xs → Has (raw (raw P)) xs a →
    Has (raw (raw P)) xs b → (o = .inv → a = b) → guarded o a b →
    Restricted P (gate o a b :: xs)

variable {P : Wire α → Prop}

theorem restrictedLoss {xs} (h : Restricted P xs) (u v : α) :
    ∃ ys i j k l, Trace P ys ∧ ys.length+i+j+k+l ≤ xs.length ∧
      ∀ a, Has (raw (raw P)) xs a → Has P ys (a ∘ face) ∧ holds u v i j k l a := by
  induction h with
  | nil =>
    refine ⟨[],0,0,0,0,.nil,by simp,?_⟩
    intro a avail
    rcases avail with ⟨s,rfl⟩ | (rfl | ⟨b,hb,rfl⟩) | bad
    · exact ⟨.inl ⟨s,rfl⟩, fun d => False.elim (d rfl), fun d => False.elim (d rfl)⟩
    · exact ⟨.inl ⟨false,rfl⟩, fun _ => ⟨.inl rfl,fun f => False.elim (f ⟨false,rfl⟩)⟩,
        fun d => False.elim (d rfl)⟩
    · rcases hb with rfl | ⟨b,hb,rfl⟩
      · exact ⟨.inl ⟨false,rfl⟩,fun d => False.elim (d rfl),
          fun _ => ⟨.inl rfl,fun f => False.elim (f (fun _ _ => rfl))⟩⟩
      · exact ⟨.inr (.inl hb),fun d => False.elim (d rfl),fun d => False.elim (d rfl)⟩
    · simp at bad
  | @add xs a b o _ ha hb unary guard ih =>
    obtain ⟨ys,i,j,k,l,ok,le,all⟩ := ih
    obtain ⟨ma,sa⟩ := all a ha
    obtain ⟨mb,sb⟩ := all b hb
    have un : o = .inv → a ∘ face = b ∘ face := fun e => by rw [unary e]
    obtain ⟨zs,tz,out,inc,sz⟩ := extend ok ma mb un
    refine ⟨zs,i+bill (startW u a b (gate o a b)),j+bill (startY v a b (gate o a b)),
      k+bill (exitW u a b (gate o a b)),l+bill (exitY v a b (gate o a b)),tz,?_,?_⟩
    · have := budget guard u v
      rw [List.length_cons]
      omega
    intro z hz
    by_cases e : z = gate o a b
    · rw [e, restrictGate]
      exact ⟨out,update sa sb⟩
    · obtain ⟨mz,sz'⟩ := all z (by simpa [Has,e] using hz)
      exact ⟨inc _ mz,keep sz' _ _ _ _⟩

theorem fourLoss {xs} (h : Restricted P xs) (out : Has (raw (raw P)) xs z)
    (one : dw u z) (two : dy v z) (nc : ¬flat z) :
    ∃ m, Realizes P (z ∘ face) m ∧ m+4 ≤ xs.length := by
  obtain ⟨ys,i,j,k,l,ok,le,all⟩ := restrictedLoss h u v
  obtain ⟨made,hw,hy⟩ := all z out
  have h1 := (hw one).1.resolve_left (fun e => nc (by rw [e]; exact ⟨false,rfl⟩))
  have h2 := (hy two).1.resolve_left (fun e => nc (by rw [e]; exact ⟨false,rfl⟩))
  have h3 := (hw one).2 nc
  have h4 := (hy two).2 (visible one)
  exact ⟨_,⟨ys,ok,made,rfl⟩,by omega⟩

#print axioms budget
#print axioms restrictedLoss
#print axioms fourLoss
end Switch
