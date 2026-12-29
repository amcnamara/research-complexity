import Graph

/-! Zero-extension and locality for the very maps tested in Graph.lean.
A coordinate outside the four blocks is constant on the finite subspace. -/
namespace HiddenRows

def fits (n : Nat) (v : State) : Prop :=
  (∀ i, bound n ≤ i → v.c i = false ∧ v.z i = false) ∧
  (∀ i, n ≤ i → v.x i = false ∧ v.y i = false)

theorem usedLt {n i : Nat} {l : Chain} (ok : legal n l) (mem : i ∈ used l) : i < n := by
  induction l with
  | nil => simp [used] at mem
  | cons e l ih =>
    simp only [used,Finset.mem_insert] at mem
    rcases mem with rfl | rfl | mem
    · exact ok.2.1
    · exact ok.2.2.1
    · exact ih ok.1 mem

theorem closed (n : Nat) (l : Chain) (ok : legal n l) (v : State) (h : fits n v) :
    fits n (S n l v) ∧ fits n (P n l v) := by
  refine ⟨⟨?_,?_⟩,⟨?_,?_⟩⟩
  · intro i hi
    simp [S,Nat.not_lt.mpr hi]
  · intro i hi
    have free : i ∉ used l := fun mem => Nat.not_lt.mpr hi (usedLt ok mem)
    simp [S,sx,sy,inactive n (probe n v.c v.x i) l free,Nat.not_lt.mpr hi]
  · intro i hi
    simp [P,show ¬i+1 < bound n by omega,(h.1 i hi).2]
  · intro i hi
    simp [P,px,py,(h.2 i hi).1,show ¬i+1 < n by omega]

theorem wordFits (n : Nat) (l : Chain) (ok : legal n l) {t : Nat} (ht : t ≤ bound n) :
    fits n (word n l t) := by
  induction t with
  | zero => rw [(start n l ok).1]; simp [fits,origin]
  | succ t ih =>
    rw [← forward n l ok t ht]
    exact (closed n l ok _ (ih (by omega))).1

inductive Wire where
  | c (i : Nat)
  | z (i : Nat)
  | x (i : Nat)
  | y (i : Nat)

def bit : Wire → State → Bool
  | .c i, v => v.c i
  | .z i, v => v.z i
  | .x i, v => v.x i
  | .y i, v => v.y i

def three (f : State → Bool) : Prop :=
  ∃ a b c : Wire, ∀ v w : State,
    bit a v = bit a w → bit b v = bit b w → bit c v = bit c w → f v = f w

def dataWire (n j : Nat) : Wire :=
  if j = n then .c 1 else .x j

theorem wireRead (n j : Nat) (v : State) :
    bit (dataWire n j) v = (probe n v.c v.x 0).data j := by
  unfold dataWire
  split <;> simp_all [bit,probe]

theorem localSx (n i : Nat) (l : Chain) : three (fun v => sx n l v.c v.x i) := by
  induction l with
  | nil => exact ⟨.c 0,.c 0,.c 0,fun _ _ _ _ _ => rfl⟩
  | cons e l ih =>
    by_cases h : i = e.row
    · refine ⟨dataWire n (parent n l),dataWire n e.spare,.c (e.late-1-1),?_⟩
      intro v w hp hs hc
      rw [wireRead,wireRead] at hp hs
      simp only [probe,bit] at hp hs hc
      simp only [sx,reply,probe,if_pos h,before,hp,hs,hc]
    · simpa only [sx,reply,probe,h,if_false] using ih

theorem localPx (n i : Nat) (l : Chain) : three (fun v => px n l v.c v.x i) := by
  induction l with
  | nil =>
    refine ⟨.x i,.x i,.x i,?_⟩
    intro v w hx _ _
    simp only [bit] at hx
    simp only [px,reply,hx]
  | cons e l ih =>
    by_cases h : i = e.row
    · refine ⟨.x i,.c e.early,.c e.late,?_⟩
      intro v w hx hd hu
      simp only [bit] at hx hd hu
      simp only [px,reply,probe,hx,hd,hu,if_pos h]
    · simpa only [px,reply,probe,h,if_false] using ih

theorem locality (n : Nat) (l : Chain) (o : Wire) :
    three (fun v => bit o (S n l v)) ∧ three (fun v => bit o (P n l v)) := by
  cases o with
  | c i =>
    constructor
    · refine ⟨.c (i-1),.c 0,.c 0,?_⟩
      intro v w h _ _
      simp only [bit] at h
      simp only [bit,S,before,h]
    · refine ⟨.c (i+1),.c 0,.c 0,?_⟩
      intro v w h _ _
      simp only [bit] at h
      simp only [bit,P,h]
  | z i =>
    constructor
    · refine ⟨.c i,.c (i-1),.z i,?_⟩
      intro v w a b c
      simp only [bit] at a b c
      simp only [bit,S,before,a,b,c]
    · exact ⟨.z i,.z i,.z i,fun _ _ h _ _ => h⟩
  | x i => exact ⟨localSx n i l,localPx n i l⟩
  | y i =>
    constructor
    · refine ⟨.c (n+1+i),.x i,.y (i-1),?_⟩
      intro v w a b c
      simp only [bit] at a b c
      simp only [bit,S,sy,a,b,c]
    · refine ⟨.c (n+3+i),.y i,.y i,?_⟩
      intro v w a b _
      simp only [bit] at a b
      simp only [bit,P,py,a,b]

def inside (n : Nat) : Wire → Prop
  | .c i | .z i => i < bound n
  | .x i | .y i => i < n

def finiteThree (n : Nat) (f : State → Bool) : Prop :=
  ∃ a b c : Wire, inside n a ∧ inside n b ∧ inside n c ∧
    ∀ v w, fits n v → fits n w →
      bit a v = bit a w → bit b v = bit b w → bit c v = bit c w → f v = f w

theorem restrictWire (n : Nat) (a : Wire) :
    ∃ b, inside n b ∧ ∀ v w, fits n v → fits n w → bit b v = bit b w → bit a v = bit a w := by
  by_cases h : inside n a
  · exact ⟨a,h,fun _ _ _ _ e => e⟩
  refine ⟨.c 0,by simp [inside,bound],?_⟩
  intro v w hv hw _
  cases a <;> simp only [inside,bit,not_lt] at h ⊢
  · exact (hv.1 _ h).1.trans (hw.1 _ h).1.symm
  · exact (hv.1 _ h).2.trans (hw.1 _ h).2.symm
  · exact (hv.2 _ h).1.trans (hw.2 _ h).1.symm
  · exact (hv.2 _ h).2.trans (hw.2 _ h).2.symm

theorem restrictThree (n : Nat) {f : State → Bool} (h : three f) : finiteThree n f := by
  obtain ⟨a,b,c,eq⟩ := h
  obtain ⟨a',ha,ea⟩ := restrictWire n a
  obtain ⟨b',hb,eb⟩ := restrictWire n b
  obtain ⟨c',hc,ec⟩ := restrictWire n c
  exact ⟨a',b',c',ha,hb,hc,fun v w hv hw x y z =>
    eq v w (ea v w hv hw x) (eb v w hv hw y) (ec v w hv hw z)⟩

def promised (n : Nat) (l : Chain) (v : State) : Prop :=
  (∀ u, fits n u → fits n (S n l u) ∧ fits n (P n l u)) ∧
  (∀ o, inside n o →
    finiteThree n (fun u => bit o (S n l u)) ∧ finiteThree n (fun u => bit o (P n l u))) ∧
  fits n origin ∧ P n l origin = origin ∧ S n l origin ≠ origin ∧
  P n l (S n l origin) = origin ∧ fits n v ∧ (∀ u, answer n l u ↔ u = v)

theorem promise {n : Nat} {l : Chain} (ok : legal n l) {v : State} (a : answer n l v) :
    promised n l v := by
  have hv := (unique n l ok v).mp a
  have zero := (start n l ok).1
  have pos : 0 < bound n := by unfold bound; omega
  refine ⟨closed n l ok,fun o _ => ⟨restrictThree n (locality n l o).1,
    restrictThree n (locality n l o).2⟩,by simp [fits,origin],(start n l ok).2,?_,?_,?_,?_⟩
  · rw [← zero,forward n l ok 0 pos]
    exact fun eq => Nat.one_ne_zero (indexUnique eq)
  · rw [← zero,forward n l ok 0 pos,backward n l ok 0 pos]
  · rw [hv]
    exact wordFits n l ok (Nat.le_refl _)
  · rw [hv]
    exact unique n l ok

theorem finiteOpposite {k : Nat} (hk : 11 ≤ k) (tr : Tree (k*(2^(2*k)/8))) :
    let n := 2^(2*k)
    ∃ l r v w, legal n l ∧ legal n r ∧ promised n l v ∧ promised n r w ∧
      v.y (n-1) ≠ w.y (n-1) ∧ run n l tr = run n r tr := by
  obtain ⟨l,r,v,w,hl,hr,a,b,d,e⟩ := opposite hk tr
  exact ⟨l,r,v,w,hl,hr,promise hl a,promise hr b,d,e⟩

-- A budget may remain unused. Keep addresses and answers as well as the leaf label.
inductive Strategy : Nat → Type where
  | stop {t : Nat} (b : Bool) : Strategy t
  | ask {t : Nat} (q : Ask) (children : Bool → Strategy t) : Strategy (t+1)

def dialogue (n : Nat) (l : Chain) : {t : Nat} → Strategy t → List (Ask × Bool) × Bool
  | _, .stop b => ([],b)
  | _, .ask q children =>
    let a := observe n l q
    let rest := dialogue n l (children a)
    ((q,a)::rest.1,rest.2)

def filler : (t : Nat) → Tree t
  | 0 => .leaf false
  | t+1 => .ask ⟨true,origin,.clock,0⟩ (fun _ => filler t)

theorem sameDialogue {n t : Nat} (tr : Strategy t) (past : Log) (x : Chain)
    (ok : legal n x) (w : survives n t past x) :
    ∃ l r, legal n l ∧ legal n r ∧ same n past x l ∧ same n past x r ∧
      l.length % 2 ≠ r.length % 2 ∧ dialogue n l tr = dialogue n r tr := by
  induction tr generalizing x past with
  | stop b =>
    obtain ⟨l,r,hl,hr,sl,sr,diff,_⟩ := collision (filler _) past x ok w
    exact ⟨l,r,hl,hr,sl,sr,diff,rfl⟩
  | ask q children ih =>
    obtain ⟨y,hy,eq,stay⟩ := w (convert n q)
    obtain ⟨l,r,hl,hr,yl,yr,diff,equal⟩ := ih (observe n y q) _ y hy stay
    have left := oneBit q (yl _ List.mem_cons_self)
    have right := oneBit q (yr _ List.mem_cons_self)
    refine ⟨l,r,hl,hr,?_,?_,diff,?_⟩
    · exact fun p hp => (eq p hp).trans (yl p (List.mem_cons_of_mem _ hp))
    · exact fun p hp => (eq p hp).trans (yr p (List.mem_cons_of_mem _ hp))
    · simp only [dialogue,← left,← right,equal]

theorem transcript {k : Nat} (hk : 11 ≤ k) (tr : Strategy (k*(2^(2*k)/8))) :
    let n := 2^(2*k)
    ∃ l r v w, legal n l ∧ legal n r ∧ promised n l v ∧ promised n r w ∧
      v.y (n-1) ≠ w.y (n-1) ∧ dialogue n l tr = dialogue n r tr := by
  intro n
  obtain ⟨l,r,hl,hr,_,_,diff,equal⟩ := sameDialogue tr [] [] (by simp [legal]) (sharp k hk)
  have pos : 0 < n := Nat.two_pow_pos _
  refine ⟨l,r,_,_,hl,hr,promise hl ((unique n l hl _).mpr rfl),
    promise hr ((unique n r hr _).mpr rfl),?_,equal⟩
  rw [colour n pos l hl,colour n pos r hr]
  simp only [ne_eq,decide_eq_decide]
  omega

#print axioms transcript
#print axioms closed
#print axioms wordFits
#print axioms locality
#print axioms finiteOpposite

end HiddenRows
