import Charges
/-! Lower bound for a switch on three fresh primary bits, and the lift
    to arbitrary common conjuncts and a multi-bit high address. -/
namespace Switch
open LateBlock

variable {α β : Type} {s : β → α} {t : Wire α} {r : Node α} {i : Bool}

theorem pinPays (k : K (t ∘ s)) (p : reads t r) : toll s r := by
  rcases p with e | e
  · exact .inl (by rw [e]; exact k)
  · exact .inr (by rw [e]; exact k)

theorem orient (p : reads t r) (k : t ∘ s = fun _ => i)
    (n : ¬ K (r.out ∘ s)) : r.op = if i then .conj else .disj := by
  cases r with
  | mk op a b un =>
    change a = t ∨ b = t at p
    change ¬K (gate op a b ∘ s) at n
    rw [restrictGate] at n
    cases op with
    | inv =>
      have e : a = t := p.elim id (fun z => (un rfl).trans z)
      rw [e,k] at n
      exact False.elim (n ⟨!i,rfl⟩)
    | conj =>
      cases i
      · exfalso
        apply n
        rcases p with e | e <;> rw [e,k] <;> exact ⟨false,by funext x; simp [gate]⟩
      · rfl
    | disj =>
      cases i
      · rfl
      · exfalso
        apply n
        rcases p with e | e <;> rw [e,k] <;> exact ⟨true,by funext x; simp [gate]⟩

variable {P : Wire α → Prop} {g : Wire α} {c : Nat}

def literal (g : Wire α) (i : Bool) : Wire (Bool × α) :=
  fun p => if p.1 = i then g p.2 else false

theorem litVar (i : Bool) (ng : ¬K g) : ¬K (literal g i) := by
  rintro ⟨k,e⟩
  exact ng ⟨k,funext (fun a => by simpa [literal] using congrFun e (i,a))⟩

theorem litLower (i : Bool) (ng : ¬K g) (cg : Lower P g c) :
    Lower (raw P) (literal g i) (c+1) := by
  intro n made
  have tr : literal g i ∘ withBit i = g := by funext a; simp [literal,withBit]
  have fl : literal g i ∘ withBit (!i) = fun _ => false := by
    funext a; cases i <;> simp [literal,withBit]
  obtain ⟨m,r,le⟩ := firstLoss (bitSlice P i (!i)) made
    (by rw [tr]; exact ng) (by rw [tr,fl]; exact fun e => ng ⟨false,e⟩)
  rw [tr] at r
  have := cg m r
  omega

def aux (g : Wire α) : Wire (Pair α) := fun p => g p.2.2 && (!p.1 || p.2.1)
def offY (p : Bool × α) : Pair α := (p.1,false,p.2)
def onW (p : Bool × α) : Pair α := (true,p)
def lift2 (g : Wire α) : Wire (Pair α) := fun p => g p.2.2

theorem pairRaw {a : Wire (Pair α)} (p : raw (raw P) a) :
    a = w ∨ a = y ∨ ∃ l, P l ∧ a = lift2 l := by
  rcases p with rfl | ⟨b,(rfl | ⟨l,pl,rfl⟩),rfl⟩
  · exact .inl rfl
  · exact .inr (.inl rfl)
  · exact .inr (.inr ⟨l,pl,rfl⟩)

theorem auxVar (ng : ¬ K g) : ¬ K (aux g) := by
  rintro ⟨k,e⟩
  exact ng ⟨k,funext (fun a => by simpa [aux] using congrFun e (false,false,a))⟩

theorem auxLower {u : α} (one : g u = true) (ng : ¬K g) (cg : Lower P g c) :
    Lower (raw (raw P)) (aux g) (c+3) := by
  intro n made
  obtain ⟨xs,h,out,rfl⟩ := explicitGates made
  by_cases high : c+3 ≤ xs.length
  · exact high
  have p1 : ∀ a, raw (raw P) a → Has (raw P) [] (a ∘ onW) := by
    intro a ha
    rcases pairRaw ha with rfl | rfl | ⟨l,pl,rfl⟩
    · exact .inl ⟨true,rfl⟩
    · exact .inr (.inl (.inl rfl))
    · exact .inr (.inl (.inr ⟨l,pl,rfl⟩))
  have p2 : ∀ a, raw (raw P) a → Has (raw P) [] (a ∘ offY) := by
    intro a ha
    rcases pairRaw ha with rfl | rfl | ⟨l,pl,rfl⟩
    · exact .inr (.inl (.inl rfl))
    · exact .inl ⟨false,rfl⟩
    · exact .inr (.inl (.inr ⟨l,pl,rfl⟩))
  have p3 : ∀ a, raw (raw P) a → Has P [] (a ∘ face) := by
    intro a ha
    rcases pairRaw ha with rfl | rfl | ⟨l,pl,rfl⟩
    · exact .inl ⟨false,rfl⟩
    · exact .inl ⟨false,rfl⟩
    · exact .inr (.inl pl)
  have e1 : aux g ∘ onW = literal g true := by
    funext a; rcases a with ⟨i,a⟩; cases i <;> simp [aux,onW,literal]
  have e2 : aux g ∘ offY = literal g false := by
    funext a; rcases a with ⟨i,a⟩; cases i <;> simp [aux,offY,literal]
  have e3 : aux g ∘ face = g := by funext a; simp [aux,face]
  have b1 := limit h out p1 (by rw [e1]; exact litLower true ng cg : Lower _ _ (c+1))
  have b2 := limit h out p2 (by rw [e2]; exact litLower false ng cg : Lower _ _ (c+1))
  have b3 := limit h out p3 (by rw [e3]; exact cg : Lower _ _ c)
  have diff1 : aux g (false,false,u) ≠ aux g (true,false,u) := by simp [aux,one]
  have diff2 : aux g (true,false,u) ≠ aux g (true,true,u) := by simp [aux,one]
  have rw1 : ∀ a, raw (raw P) a → a (false,false,u) ≠ a (true,false,u) → a = w := by
    intro a ha d
    rcases pairRaw ha with rfl | rfl | ⟨l,_,rfl⟩
    · rfl
    all_goals exact False.elim (d rfl)
  have ry1 : ∀ a, raw (raw P) a → a (true,false,u) ≠ a (true,true,u) → a = y := by
    intro a ha d
    rcases pairRaw ha with rfl | rfl | ⟨l,_,rfl⟩
    · exact False.elim (d rfl)
    · rfl
    · exact False.elim (d rfl)
  have rw2 := reader h out rw1 diff1 (fun e => ng ⟨false,by rw [←e3,e]; rfl⟩)
  have ry2 := reader h out ry1 diff2 (fun e => ng ⟨false,by rw [←e3,e]; rfl⟩)
  have a1 := mustPass (s := onW) h out
    (fun a ha d => by rw [rw1 a ha d]; exact ⟨true,rfl⟩) diff1
    (by rw [e1]; exact litVar true ng) (by omega)
  have a2 := mustPass (s := offY) h out
    (fun a ha d => by rw [ry1 a ha d]; exact ⟨false,rfl⟩) diff2
    (by rw [e2]; exact litVar false ng) (by omega)
  have A : ∀ r ∈ xs, reads w r → r.op = .conj :=
    fun r m p => orient (i := true) (s := onW) p rfl (a1 r m (pinPays ⟨true,rfl⟩ p))
  have B : ∀ r ∈ xs, reads y r → r.op = .disj :=
    fun r m p => orient (i := false) (s := offY) p rfl (a2 r m (pinPays ⟨false,rfl⟩ p))
  let pw := fun r : Node (Pair α) => reads w r ∧ r.op = .conj
  let py := fun r : Node (Pair α) => reads y r ∧ r.op = .disj
  let ex := escape (@face α) (false,false,u) (true,false,u)
  obtain ⟨a,ma,pa⟩ := rw2
  obtain ⟨b,mb,pb⟩ := ry2
  have ha := positive (xs := xs) (p := pw) ⟨a,ma,pa,A a ma pa⟩
  have hb := positive (xs := xs) (p := py) ⟨b,mb,pb,B b mb pb⟩
  have hx : 1 ≤ fees ex xs := positive (needExit h out
    (fun a ha d => by rw [rw1 a ha d]; exact ⟨false,rfl⟩) diff1 (by rw [e3]; exact ng))
  have ab := together (xs := xs) (p := pw) (q := py)
    (fun _ p q => by have := p.2.symm.trans q.2; contradiction)
  have total := divide (xs := xs) (p := fun r => pw r ∨ py r) (q := ex) (r := toll face)
    (by rintro r (p | p) <;> exact pinPays ⟨false,rfl⟩ p.1) (fun _ p => escaped p)
    (by
      intro r p e
      rcases p with p | p
      · have op := orient (s := face) (i := false) p.1 rfl e.1
        rw [p.2] at op
        contradiction
      · rcases p.1 with l | l <;> rcases e.2 with ⟨ka,da⟩ | ⟨kb,db⟩
        · rw [l] at da; exact da rfl
        · exact e.1 (bothFlat (by rw [l]; exact ⟨false,rfl⟩) kb)
        · exact e.1 (bothFlat ka (by rw [l]; exact ⟨false,rfl⟩))
        · rw [l] at db; exact db rfl)
  omega
#print axioms auxLower
/-- Before the first unclassified paid gate, the first pair has a
    known polarity on every wire. In particular a direct OR with t
    either agrees on that pair or agrees on the second pair. -/
inductive Test where
  | first | second | third

def directions (a b c d e : α) : Test → α × α
  | .first => (a,b)
  | .second => (a,c)
  | .third => (d,e)

def wrong (t : Wire α) (r : Node α) := reads t r ∧ r.op ≠ .conj
def firstAnd (x : Wire α) (r : Node α) := reads x r ∧ r.op = .conj

theorem missing {a b c d e : α} {x : Wire α}
    (sx : x ∘ s = fun _ => false) (st : t ∘ s = fun _ => true)
    (xb : x b = false) (xd : x d = false) (xe : x e = false)
    (ta : t a = false) (tb : t b = false) (tc : t c = true)
    (r : Node α) (exc : firstAnd x r ∨ wrong t r) :
    freePin (directions a b c d e) .first s r := by
  rcases exc with ⟨p,op⟩ | ⟨p,op⟩
  · refine ⟨?_,fun _ _ => ⟨⟨.third,?_⟩,fun _ => ?_⟩⟩
    · rw [Node.out,restrictGate,op]
      rcases p with f | f <;> rw [f,sx] <;> exact ⟨false,by funext z; simp [gate]⟩
    · change r.out d = r.out e
      rw [Node.out,op]
      rcases p with f | f <;> simp [gate,f,xd,xe]
    · change r.out b = false
      rcases p with f | f <;> simp [Node.out,gate,op,f,xb]
  refine ⟨Classical.byContradiction (fun n => op (orient p st n)),?_⟩
  intro oa ob
  change r.a a = false → r.a b = false at oa
  change r.b a = false → r.b b = false at ob
  cases h : r.op with
  | conj => exact False.elim (op h)
  | inv =>
    have f := p.elim id (fun z => (r.unary h).trans z)
    have eq : r.out a = r.out b := by simp [Node.out,h,gate,f,ta,tb]
    exact ⟨⟨.first,eq⟩,fun e => eq.symm.trans e⟩
  | disj =>
    have ca : r.out c = true := by
      rcases p with f | f <;> simp [Node.out,h,gate,f,tc]
    have ord : r.out a = false → r.out b = false := by
      simp only [Node.out,h,gate,Bool.or_eq_false_iff]
      exact fun e => ⟨oa e.1,ob e.2⟩
    refine ⟨?_,ord⟩
    cases eq : r.out a with
    | true => exact ⟨.second,eq.trans ca.symm⟩
    | false => exact ⟨.first,eq.trans (ord eq).symm⟩
theorem allReaders {x f : Wire α} {rs : List (Node α)} {a b c d e : α}
    (h : Wired P rs) (out : has P rs f)
    (first : ∃ r ∈ rs, firstAnd x r)
    (sx : x ∘ s = fun _ => false) (st : t ∘ s = fun _ => true)
    (xb : x b = false) (xd : x d = false) (xe : x e = false)
    (ta : t a = false) (tb : t b = false) (tc : t c = true)
    (prim : ∀ l, P l → silent (directions a b c d e) .first s l)
    (changes : ∀ i, ¬equalAt (directions a b c d e) f i)
    (nc : ¬K (f ∘ s)) (le : fees (toll s) rs ≤ 3) :
    ∀ r ∈ rs, reads t r → r.op = .conj := by
  intro r mem p
  apply Classical.byContradiction
  intro bad
  have n1 := positive first
  have n2 := positive (xs := rs) (p := wrong t) ⟨r,mem,p,bad⟩
  have both := together (xs := rs) (p := firstAnd x) (q := wrong t)
    (fun _ i j => j.2 i.2)
  let exc := fun r => firstAnd x r ∨ wrong t r
  have n3 := twoExtra (exc := exc) h out prim (missing sx st xb xd xe ta tb tc) changes nc
  have tot := divide (xs := rs) (p := exc) (q := extra s exc) (r := toll s)
    (by
      rintro r (v | v)
      · exact pinPays ⟨false,sx⟩ v.1
      · exact pinPays ⟨true,st⟩ v.1)
    (fun _ e => e.1) (fun _ a b => b.2 a)
  change _ ≤ fees exc rs at both
  omega

abbrev Tri (α : Type) := Pair (Bool × α)
def x : Wire (Tri α) := fun p => p.2.2.1
def singleSwitch (g : Wire α) : Wire (Tri α) :=
  fun p => g p.2.2.2 && (if p.1 then p.2.1 else p.2.2.1)
def useX (p : Pair α) : Tri α := (p.1,p.2.1,true,p.2.2)
def testW (p : Bool × α) : Tri α := (true,p.1,false,p.2)
def testY (p : Bool × α) : Tri α := (p.1,true,false,p.2)
abbrev pins (P : Wire α → Prop) := raw (raw (raw P))

theorem prim3 {a : Wire (Tri α)} (pa : pins P a) :
    a = w ∨ a = y ∨ a = x ∨ ∃ b, P b ∧ a = fun p => b p.2.2.2 := by
  rcases pairRaw pa with e | e | ⟨l,(rfl|⟨b,pb,rfl⟩),rfl⟩
  · exact .inl e
  · exact .inr (.inl e)
  · exact .inr (.inr (.inl rfl))
  · exact .inr (.inr (.inr ⟨b,pb,rfl⟩))

def active (a : α) : Tri α := (false,false,true,a)
def base (a : α) : Tri α := (false,false,false,a)
def leftOff (a : α) : Tri α := (true,false,false,a)
def rightOff (a : α) : Tri α := (false,true,false,a)
def finalOn (a : α) : Tri α := (true,true,false,a)
def alongW (a : α) := directions (active a) (base a) (leftOff a) (rightOff a) (finalOn a)
def alongY (a : α) := directions (active a) (base a) (rightOff a) (leftOff a) (finalOn a)

theorem primW (u : α) : ∀ a, pins P a → silent (alongW u) .first testW a := by
  intro a ha
  rcases prim3 ha with rfl | rfl | rfl | ⟨l,_,rfl⟩
  · exact ⟨⟨.first,rfl⟩,fun n => False.elim (n ⟨true,rfl⟩),fun _ => rfl⟩
  · exact ⟨⟨.first,rfl⟩,fun _ i => by cases i <;> rfl,fun _ => rfl⟩
  · exact ⟨⟨.third,rfl⟩,fun n => False.elim (n ⟨false,rfl⟩),fun _ => rfl⟩
  · exact ⟨⟨.first,rfl⟩,fun _ i => by cases i <;> rfl,id⟩

theorem primY (u : α) : ∀ a, pins P a → silent (alongY u) .first testY a := by
  intro a ha
  rcases prim3 ha with rfl | rfl | rfl | ⟨l,_,rfl⟩
  · exact ⟨⟨.first,rfl⟩,fun _ i => by cases i <;> rfl,fun _ => rfl⟩
  · exact ⟨⟨.first,rfl⟩,fun n => False.elim (n ⟨true,rfl⟩),fun _ => rfl⟩
  · exact ⟨⟨.third,rfl⟩,fun n => False.elim (n ⟨false,rfl⟩),fun _ => rfl⟩
  · exact ⟨⟨.first,rfl⟩,fun _ i => by cases i <;> rfl,id⟩

theorem guardedTrace {rs : List (Node (Pair α))} (h : Wired (raw (raw P)) rs)
    (a : ∀ r ∈ rs, reads w r → r.op = .conj)
    (b : ∀ r ∈ rs, reads y r → r.op = .conj) : Restricted P (signals rs) := by
  induction h with
  | nil => exact .nil
  | add r _ ha hb ih =>
    apply Restricted.add (ih (fun v hv => a v (List.mem_cons_of_mem _ hv))
      (fun v hv => b v (List.mem_cons_of_mem _ hv))) ha hb r.unary
    exact fun p => p.elim (a _ (by simp)) (b _ (by simp))
/-- No gate structure premise remains. The low core can start with
    arbitrary named primary wires, all independent of the three bits. -/
theorem five {u : α} (one : g u = true) (ng : ¬ K g) (cg : Lower P g c) :
    Lower (pins P) (singleSwitch g) (c+5) := by
  intro n made
  obtain ⟨xs,h,out,rfl⟩ := explicitGates made
  by_cases high : c+5 ≤ xs.length
  · exact high
  have px : ∀ a, pins P a → Has (raw (raw P)) [] (a ∘ useX) := by
    intro a pa
    rcases prim3 pa with rfl | rfl | rfl | ⟨b,hb,rfl⟩
    · exact .inr (.inl (.inl rfl))
    · exact .inr (.inl (.inr ⟨Prod.fst,.inl rfl,rfl⟩))
    · exact .inl ⟨true,rfl⟩
    · exact .inr (.inl (.inr ⟨b ∘ Prod.snd,.inr ⟨b,hb,rfl⟩,rfl⟩))
  have pw : ∀ a, pins P a → Has (raw P) [] (a ∘ testW) := by
    intro a pa
    rcases prim3 pa with rfl | rfl | rfl | ⟨b,hb,rfl⟩
    · exact .inl ⟨true,rfl⟩
    · exact .inr (.inl (.inl rfl))
    · exact .inl ⟨false,rfl⟩
    · exact .inr (.inl (.inr ⟨b,hb,rfl⟩))
  have py : ∀ a, pins P a → Has (raw P) [] (a ∘ testY) := by
    intro a pa
    rcases prim3 pa with rfl | rfl | rfl | ⟨b,hb,rfl⟩
    · exact .inr (.inl (.inl rfl))
    · exact .inl ⟨true,rfl⟩
    · exact .inl ⟨false,rfl⟩
    · exact .inr (.inl (.inr ⟨b,hb,rfl⟩))
  have ex : singleSwitch g ∘ useX = aux g := by
    funext a; rcases a with ⟨i,j,a⟩; cases i <;> simp [useX,singleSwitch,aux]
  have ew : singleSwitch g ∘ testW = literal g true := by
    funext a; rcases a with ⟨i,a⟩; cases i <;> simp [testW,singleSwitch,literal]
  have ey : singleSwitch g ∘ testY = literal g true := by
    funext a; rcases a with ⟨i,a⟩; cases i <;> simp [testY,singleSwitch,literal]
  have ef : singleSwitch g ∘ face = literal g true := by
    funext a; rcases a with ⟨i,a⟩; cases i <;> simp [face,singleSwitch,literal]
  have lx := limit h out px (by rw [ex]; exact auxLower one ng cg : Lower _ _ (c+3))
  have lw := limit h out pw (by rw [ew]; exact litLower true ng cg : Lower _ _ (c+1))
  have ly := limit h out py (by rw [ey]; exact litLower true ng cg : Lower _ _ (c+1))
  have dc : singleSwitch g (active u) ≠ singleSwitch g (base u) := by
    simp [singleSwitch,active,base,one]
  have only : ∀ a, pins P a → a (active u) ≠ a (base u) → a = x := by
    intro a pa diff
    rcases prim3 pa with rfl | rfl | rfl | ⟨_,_,rfl⟩ <;> first | rfl | exact False.elim (diff rfl)
  have nx : ¬ K (singleSwitch g ∘ useX) := by rw [ex]; exact auxVar ng
  obtain ⟨r,mr,pr⟩ := reader h out only dc (fun e => nx (by rw [e]; exact ⟨true,rfl⟩))
  have pass := mustPass (s := useX) h out
    (fun a pa d => by rw [only a pa d]; exact ⟨true,rfl⟩) dc nx (by omega)
  have first : ∃ r ∈ xs, firstAnd x r :=
    ⟨r,mr,pr,orient (s := useX) (i := true) pr rfl (pass _ mr (pinPays ⟨true,rfl⟩ pr))⟩
  have dw' : ∀ i, ¬equalAt (alongW u) (singleSwitch g) i := by
    intro i
    cases i <;> simp [equalAt,alongW,directions,active,base,leftOff,rightOff,finalOn,singleSwitch,one]
  have dy' : ∀ i, ¬equalAt (alongY u) (singleSwitch g) i := by
    intro i
    cases i <;> simp [equalAt,alongY,directions,active,base,leftOff,rightOff,finalOn,singleSwitch,one]
  have aw := allReaders (s := testW) (t := w) h out first rfl rfl
    rfl rfl rfl rfl rfl rfl (primW u) dw' (by rw [ew]; exact litVar true ng) (by omega)
  have ay := allReaders (s := testY) (t := y) h out first rfl rfl
    rfl rfl rfl rfl rfl rfl (primY u) dy' (by rw [ey]; exact litVar true ng) (by omega)
  obtain ⟨m,small,le⟩ := fourLoss (u := (true,u)) (v := (false,u))
    (guardedTrace h aw ay) out
    (by simp [dw,singleSwitch,one]) (by simp [dy,singleSwitch,one])
    (by unfold flat; rw [ef]; exact litVar true ng)
  rw [ef] at small
  have := litLower true ng cg m small
  simp only [signals,List.length_map] at le
  omega

#print axioms allReaders
#print axioms five
def picked (g : Wire α) : Wire (Pair α) := fun a => g a.2.2 && a.2.1
def other (g : Wire α) : Wire (Pair α) := fun a => g a.2.2 && a.1
def switched (g : Wire α) (h : Nat) := blocks (picked g) (other g) (h+1)
def selected (g : Wire α) : (k : Nat) → Wire (Dom α k)
  | 0 => g
  | k+1 => literal (selected g k) true

theorem highLower {u : α} (one : g u = true) (ng : ¬ K g) (cg : Lower P g c)
    (h : Nat) : ¬K (switched g h) ∧
      Lower (inputs (raw (raw P)) (h+1)) (switched g h) (c+5+h) := by
  have np : ¬K (picked g) := by
    rintro ⟨i,e⟩
    exact ng ⟨i,funext (fun t => by simpa [picked] using congrFun e (false,true,t))⟩
  have diff : picked g ≠ other g := fun e => by
    have := congrFun e (false,true,u)
    simp [picked,other,one] at this
  refine ⟨blocksVar np _ _,?_⟩
  induction h with
  | zero =>
    have eq : switched g 0 = singleSwitch g := by
      funext p
      change Tri α at p
      rcases p with ⟨i,j,l,t⟩
      cases i <;> rfl
    rw [eq]
    exact five one ng cg
  | succ h ih =>
    intro n made
    obtain ⟨m,r,le⟩ := strip np diff made
    have := ih m r
    omega

theorem manyLower (ng : ¬K g) (cg : Lower P g c) (k : Nat) :
    ¬K (selected g k) ∧ Lower (inputs P k) (selected g k) (c+k) := by
  induction k with
  | zero => exact ⟨ng,cg⟩
  | succ k ih => exact ⟨litVar true ih.1, litLower true ih.1 ih.2⟩

theorem switchLower {u : α} (one : g u = true) (ng : ¬K g) (cg : Lower P g c)
    (h k : Nat) : Lower (inputs (inputs (raw (raw P)) (h+1)) k)
    (selected (switched g h) k) (c+(k+1)+(h+1)+3) := by
  have high := highLower one ng cg h
  rw [show c+(k+1)+(h+1)+3 = c+5+h+k by omega]
  exact (manyLower high.1 high.2 k).2

/-- Lift an old trace to one new primary bit without spending a gate. -/
def up (g : Wire α) : Wire (Bool × α) := g ∘ Prod.snd

theorem raised {xs : List (Wire α)} (h : Has P xs g) :
    Has (raw P) (xs.map up) (up g) := by
  rcases h with ⟨i,rfl⟩ | p | a
  · exact .inl ⟨i,rfl⟩
  · exact .inr (.inl (.inr ⟨g,p,rfl⟩))
  · exact .inr (.inr (List.mem_map_of_mem a))

theorem liftTrace {xs : List (Wire α)} (h : Trace P xs) :
    Trace (raw P) (xs.map up) := by
  induction h with
  | nil => exact .nil
  | @add xs a b o _ ha hb un ih =>
    rw [List.map_cons,up,restrictGate]
    exact .add ih (raised ha) (raised hb) (fun e => by rw [un e])

theorem manyUpper (made : Realizes P g c) (k : Nat) :
    Realizes (inputs P k) (selected g k) (c+k) := by
  induction k with
  | zero => exact made
  | succ k ih =>
    obtain ⟨xs,h,out,eq⟩ := ih
    have eqn : selected g (k+1) = gate .conj (up (selected g k)) Prod.fst := by
      funext p
      change Bool × Dom α k at p
      rcases p with ⟨i,p⟩
      cases i <;> simp [selected,literal,up,gate]
    rw [eqn]
    exact ⟨_,.add (liftTrace h) (raised out) (.inr (.inl (.inl rfl)))
      (fun e => by contradiction),.inr (.inr (.head _)),by simp [eq,Nat.add_assoc]⟩

def control (α : Type) : (h : Nat) → Wire (Dom α (h+1))
  | 0 => Prod.fst
  | h+1 => gate .conj Prod.fst (up (control α h))

theorem build {xs : List (Wire α)} (tr : Trace P xs) (h : Nat) :
    ∃ vs, Trace (inputs P (h+1)) vs ∧ vs.length = xs.length+h ∧
      Has (inputs P (h+1)) vs (control α h) ∧
      ∀ l, Has P xs l → Has (inputs P (h+1)) vs (rep l (h+1)) := by
  induction h with
  | zero =>
    exact ⟨_,liftTrace tr,by simp,.inr (.inl (.inl rfl)),fun _ a => raised a⟩
  | succ h ih =>
    obtain ⟨vs,tv,eq,co,all⟩ := ih
    exact ⟨_,.add (liftTrace tv) (.inr (.inl (.inl rfl))) (raised co)
      (fun e => by contradiction),by simp [eq,Nat.add_assoc],.inr (.inr (.head _)),
      fun l a => available (raised (all l a)) _⟩

def choose (l t x y : Wire α) : Wire α :=
  gate .conj l (gate .disj (gate .conj (gate .inv t t) x) (gate .conj t y))

theorem chooseFive {xs : List (Wire α)} {t x y : Wire α}
    (tr : Trace P xs) (l : Has P xs g) (ht : Has P xs t)
    (hx : Has P xs x) (hy : Has P xs y) : Realizes P (choose g t x y) (xs.length+5) := by
  have neg : Trace P (gate .inv t t :: xs) := .add tr ht ht (fun _ => rfl)
  have head {z : Wire α} {vs} : Has P (z::vs) z := .inr (.inr (.head _))
  have a := Trace.add (o := .conj) neg head (available hx _) (fun e => by contradiction)
  have b := Trace.add (o := .conj) a (available (available ht _) _) (available (available hy _) _)
    (fun e => by contradiction)
  have both := Trace.add (o := .disj) b (available head _) head (fun e => by contradiction)
  have z := Trace.add (o := .conj) both (available (available (available (available l _) _) _) _)
    head (fun e => by contradiction)
  exact ⟨_,z,head,rfl⟩

theorem blocksEq (a b : Wire α) (h : Nat) (v : Dom α (h+1)) :
    blocks a b (h+1) v = if control α h v then rep b (h+1) v else rep a (h+1) v := by
  induction h with
  | zero => rfl
  | succ h ih =>
    change Bool × Dom α (h+1) at v
    rcases v with ⟨i,v⟩
    cases i
    · rfl
    · exact ih v

theorem repGate (o : Op) (a b : Wire α) (h : Nat) :
    rep (gate o a b) h = gate o (rep a h) (rep b h) := by
  induction h with
  | zero => rfl
  | succ h ih => rw [rep,ih,restrictGate]; rfl

theorem highUpper (made : Realizes P g c) (h : Nat) :
    Realizes (inputs (raw (raw P)) (h+1)) (switched g h) (c+h+5) := by
  obtain ⟨xs,tr,out,eq⟩ := made
  obtain ⟨vs,tv,len,co,all⟩ := build (liftTrace (liftTrace tr)) h
  have tx := chooseFive tv (all _ (raised (raised out))) co
    (all y (.inr (.inl (.inr ⟨Prod.fst,.inl rfl,rfl⟩)))) (all w (.inr (.inl (.inl rfl))))
  have f : switched g h =
      choose (rep (up (up g)) (h+1)) (control (Pair α) h) (rep y (h+1)) (rep w (h+1)) := by
    funext v
    rw [switched,blocksEq]
    change (if control (Pair α) h v then rep (gate .conj (up (up g)) w) (h+1) v
      else rep (gate .conj (up (up g)) y) (h+1) v) = _
    rw [repGate,repGate,choose]
    cases b : control (Pair α) h v <;> simp [gate,b]
  rw [f]
  simp only [len,List.length_map,eq] at tx
  exact tx

theorem switchUpper (made : Realizes P g c) (h k : Nat) :
    Realizes (inputs (inputs (raw (raw P)) (h+1)) k) (selected (switched g h) k)
      (c+(k+1)+(h+1)+3) := by
  rw [show c+(k+1)+(h+1)+3 = c+h+5+k by omega]
  exact manyUpper (highUpper made h) k

#print axioms switchLower
#print axioms switchUpper
#print axioms manyLower
#print axioms manyUpper
end Switch
