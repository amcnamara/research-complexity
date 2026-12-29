import Adaptive
import Mathlib.Data.Nat.Find

/-! The graph from family.md, indexed from zero. Vectors are extended by zero.
Out-of-range entries of arbitrary vectors are also covered by the edge test.
The data maps use exactly the reply of Adaptive.lean. -/
namespace HiddenRows
open Finset

abbrev Vec := Nat → Bool

def tick (t : Nat) : Vec := fun i => decide (i < t)
def before (c : Vec) (i : Nat) := if i = 0 then true else c (i-1)
def bound (n : Nat) := 2*n+2

@[ext] structure State where
  c : Vec
  z : Vec
  x : Vec
  y : Vec

def probe (n : Nat) (c x : Vec) (i : Nat) : Q where
  row := i
  data := fun j => if j = n then c 1 else x j
  time := c
  gate := fun u => before c (u-1)

def sx (n : Nat) (l : Chain) (c x : Vec) : Vec :=
  fun i => (reply n (probe n c x i) l).1

def px (n : Nat) (l : Chain) (c x : Vec) : Vec :=
  fun i => x i && !(reply n (probe n c (fun _ => false) i) l).2

def sy (n : Nat) (c x y : Vec) : Vec :=
  fun i => decide (i < n) && c (n+1+i) && (x i ^^ (if i = 0 then false else y (i-1)))

def py (n : Nat) (c y : Vec) : Vec :=
  fun i => decide (i+1 < n) && c (n+3+i) && y i

def S (n : Nat) (l : Chain) (v : State) : State where
  c := fun i => decide (i < bound n) && before v.c i
  z := fun i => decide (i < bound n) && v.c i && !before v.c i && !v.z i
  x := sx n l v.c v.x
  y := sy n v.c v.x v.y

def P (n : Nat) (l : Chain) (v : State) : State where
  c := fun i => decide (i+1 < bound n) && v.c (i+1)
  z := v.z
  x := px n l v.c v.x
  y := py n v.c v.y

def dataAt : Chain → Nat → Vec
  | [], _, _ => false
  | e::l, t, i => if i = e.row then decide (e.late ≤ t) else dataAt l t i

def parity (x : Vec) : Nat → Bool
  | 0 => false
  | i+1 => x i ^^ parity x i

def outAt (n : Nat) (l : Chain) (t : Nat) : Vec :=
  fun i => decide (i < n ∧ n+3+i ≤ t) && parity (dataAt l (n+2)) (i+1)

def word (n : Nat) (l : Chain) (t : Nat) : State :=
  ⟨tick t, fun _ => false, dataAt l t, outAt n l t⟩

theorem shift (t i : Nat) : before (tick t) i = tick (t+1) i := by
  by_cases h : i = 0
  · simp [h, before, tick]
  · simp only [before, h, if_false, tick, decide_eq_decide]
    omega

theorem noneAt {l : Chain} {i : Nat} (free : i ∉ used l) (t : Nat) :
    dataAt l t i = false := by
  induction l with
  | nil => rfl
  | cons e l ih =>
    simp only [used, mem_insert, not_or] at free
    rw [dataAt, if_neg free.1, ih free.2.2]

theorem parentAt {l : Chain} {n : Nat} (ok : legal n l) (x : Vec) (t : Nat)
    (ag : ∀ i ∈ used l, x i = dataAt l t i) :
    (if parent n l = n then tick t 1 else x (parent n l)) = decide (birth l ≤ t) := by
  cases l with
  | nil => simp [parent,tick,birth,decide_eq_decide]; omega
  | cons e l =>
    have ne := Nat.ne_of_lt ok.2.1
    simp [parent, ne, ag e.row (by simp [used]), dataAt, birth]

theorem hiddenStep (t : Nat) {n : Nat} (l : Chain) (ok : legal n l) (x : Vec)
    (fixed : ∀ i ∈ used l, px n l (tick (t+1)) (sx n l (tick t) x) i = x i) :
    ∀ i ∈ used l, x i = dataAt l t i := by
  induction l with
  | nil => simp [used]
  | cons e l ih =>
    obtain ⟨ok,_,sp_lt,ne,free,spare,dp,du,prev,_⟩ := ok
    have tail : ∀ i ∈ used l, x i = dataAt l t i := by
      apply ih ok
      intro i hi
      have diff : i ≠ e.row := fun h => free (h ▸ hi)
      have f := fixed i (by simp [used, hi])
      simpa only [px,sx,reply,probe,diff,if_false] using f
    have zero : x e.spare = false := by
      have f := fixed e.spare (by simp [used])
      have fst := inactive n (probe n (tick t) x e.spare) l
        spare
      have drop : sx n (e::l) (tick t) x e.spare = false := by
        change (reply n (probe n (tick t) x e.spare) (e::l)).1 = false
        rw [reply, if_neg (show (probe n (tick t) x e.spare).row ≠ e.row from Ne.symm ne), fst]
      simp only [px, drop, Bool.false_and] at f
      exact f.symm
    intro i hi
    by_cases row : i = e.row
    · subst i
      have f := fixed e.row (by simp [used])
      have sp : e.spare ≠ n := by omega
      have mem := parentAt ok x t tail
      simp only [px, sx, reply, probe, eq_self_iff_true, if_true, mem, if_neg sp, zero,
        Bool.xor_false] at f
      simp only [shift,tick] at f
      rw [dataAt,if_pos rfl,← f]
      by_cases a : e.late ≤ t
      · simp [a, show birth l ≤ t by omega, show e.late-1 < t+1 by omega,
          show e.early < t+1 by omega, show e.late < t+1 by omega]
      · by_cases b : e.late = t+1
        · simp [a, show e.early < t+1 by omega, b]
        · simp [a, show ¬ e.late-1 < t+1 by omega]
    · rw [dataAt,if_neg row]
      simp only [used,mem_insert,row,false_or] at hi
      rcases hi with rfl | old
      · exact zero.trans (noneAt spare t).symm
      · exact tail _ old

theorem dataCorrect (t : Nat) {n : Nat} (l : Chain) (ok : legal n l) (x : Vec)
    (fixed : px n l (tick (t+1)) (sx n l (tick t) x) = x) :
    x = dataAt l t := by
  funext i
  by_cases h : i ∈ used l
  · exact hiddenStep t l ok x (fun j _ => congrFun fixed j) i h
  have e := congrFun fixed i
  have zero : sx n l (tick t) x i = false :=
    congrArg Prod.fst (inactive n (probe n (tick t) x i) l h)
  rw [noneAt h t,← e]
  simp only [px,zero,Bool.false_and]

theorem dataNext (t : Nat) {n : Nat} (l : Chain) (ok : legal n l) (x : Vec)
    (ag : ∀ i ∈ used l, x i = dataAt l t i) :
    sx n l (tick t) x = dataAt l (t+1) := by
  induction l with
  | nil => rfl
  | cons e l ih =>
    obtain ⟨ok,_,sp,ne,free,spare,_,_,prev,_⟩ := ok
    have tail : ∀ i ∈ used l, x i = dataAt l t i := by
      intro i hi
      have ne' : i ≠ e.row := fun h => free (h ▸ hi)
      simpa only [dataAt, if_neg ne'] using ag i (by simp [used, hi])
    have zero : x e.spare = false := by
      simpa [dataAt,Ne.symm ne,noneAt spare t] using ag e.spare (by simp [used])
    funext i
    by_cases row : i = e.row
    · subst i
      have mem := parentAt ok x t tail
      simp only [sx,reply,probe,eq_self_iff_true,if_true,mem,if_neg (Nat.ne_of_lt sp),zero,
        Bool.xor_false,dataAt]
      rw [Bool.eq_iff_iff]
      simp only [shift,tick,Bool.and_eq_true,decide_eq_true_eq]
      omega
    · simpa only [sx,reply,probe,row,if_false,dataAt] using congrFun (ih ok tail) i

theorem dataPrev (t : Nat) (l : Chain) (n : Nat) (ok : legal n l) :
    px n l (tick (t+1)) (dataAt l (t+1)) = dataAt l t := by
  induction l with
  | nil => rfl
  | cons e l ih =>
    obtain ⟨ok,_,_,_,_,_,_,du,_,_⟩ := ok
    funext i
    by_cases row : i = e.row
    · subst i
      simp only [px,reply,probe,eq_self_iff_true,if_true,dataAt,tick]
      by_cases a : e.late ≤ t
      · simp [a, show e.late ≤ t+1 by omega, show e.early < t+1 by omega,
          show e.late < t+1 by omega]
      · by_cases b : e.late = t+1
        · simp [a, show e.early < t+1 by omega, b]
        · simp [a, show ¬ e.late ≤ t+1 by omega]
    · simpa only [px,reply,probe,row,if_false,dataAt] using congrFun (ih ok) i

theorem stable {n : Nat} (l : Chain) (ok : legal n l) {t : Nat} (ht : n+2 ≤ t) :
    dataAt l t = dataAt l (n+2) := by
  induction l with
  | nil => rfl
  | cons e l ih =>
    obtain ⟨ok,_,_,_,_,_,_,_,_,cap⟩ := ok
    funext i
    simp [dataAt,cap,cap.trans ht,ih ok]

theorem parityChange (x y : Vec) (j : Nat) (xj : x j = true) (yj : y j = false)
    (sameAt : ∀ i, i ≠ j → x i = y i) (d : Nat) :
    parity x d = (decide (j < d) ^^ parity y d) := by
  induction d with
  | zero => simp [parity]
  | succ i ih =>
    rw [parity,parity,ih]
    by_cases eq : i = j
    · subst i
      simp [xj,yj]
    · rw [sameAt i eq, show decide (j < i+1) = decide (j < i) by
        simp only [decide_eq_decide]; omega]
      cases y i <;> cases decide (j < i) <;> simp

theorem finalBit {n : Nat} (l : Chain) (ok : legal n l) :
    parity (dataAt l (n+2)) n = decide (l.length % 2 = 1) := by
  induction l with
  | nil =>
    have allZeros : ∀ i, parity (dataAt [] (n+2)) i = false := by
      intro i
      induction i with
      | zero => rfl
      | succ i ih => rw [parity,ih]; rfl
    simp [allZeros]
  | cons e l ih =>
    obtain ⟨ok,lim,_,_,free,_,_,_,_,cap⟩ := ok
    rw [parityChange _ (dataAt l (n+2)) e.row (by simp [dataAt,cap])
      (noneAt free _) (by intro i hi; simp [dataAt,hi]), ih ok]
    rw [Bool.eq_iff_iff]
    simp only [List.length_cons,decide_eq_true lim,Bool.true_xor,
      Bool.not_eq_true,decide_eq_false_iff_not,decide_eq_true_eq]
    simp
    omega

theorem yNext (n : Nat) (l : Chain) (ok : legal n l) (t : Nat) :
    sy n (tick t) (dataAt l t) (outAt n l t) = outAt n l (t+1) := by
  funext i
  by_cases hit : i < n ∧ n+3+i ≤ t+1
  · have st := stable l ok (t := t) (by omega)
    have go : n+1+i < t := by omega
    cases i with
    | zero =>
      simp [sy, outAt, tick, hit, hit.1, go, st, parity]
    | succ i =>
      have earlier : i < n ∧ n+3+i ≤ t := by omega
      simp only [sy, tick, outAt, hit, earlier, hit.1, go, st, decide_true,
        Bool.true_and, Nat.succ_ne_zero, if_false, Nat.add_sub_cancel, parity, and_self]
  · have no : ¬ (i < n ∧ n+1+i < t) := by omega
    by_cases small : i < n
    · simp [sy, tick, outAt, hit, show ¬n+1+i < t by omega]
    · simp [sy, outAt, small]

theorem yPrev (n : Nat) (l : Chain) (t : Nat) (lt : t < bound n) :
    py n (tick (t+1)) (outAt n l (t+1)) = outAt n l t := by
  unfold bound at lt
  funext i
  by_cases hit : i < n ∧ n+3+i ≤ t
  · have next : i < n ∧ n+3+i ≤ t+1 := by omega
    simp [py, outAt, tick, hit, next, show i+1 < n by omega, show n+3+i < t+1 by omega]
  · by_cases small : i+1 < n
    · simp [py, outAt, tick, hit, show ¬n+3+i < t+1 by omega]
    · simp [py, outAt, small,hit]

theorem yOnly (n : Nat) (l : Chain) (ok : legal n l) (t : Nat) (lt : t < bound n)
    (y : Vec) (fixed : py n (tick (t+1)) (sy n (tick t) (dataAt l t) y) = y) :
    y = outAt n l t := by
  have also := yPrev n l t lt
  rw [← yNext n l ok t] at also
  funext i
  induction i with
  | zero =>
    exact (congrFun fixed 0).symm.trans (congrFun also 0)
  | succ i ih =>
    refine (congrFun fixed (i+1)).symm.trans (Eq.trans ?_ (congrFun also (i+1)))
    simp [py, sy, ih]

theorem onlyClock (n : Nat) (l : Chain) (v : State) (eq : P n l (S n l v) = v) :
    ∃ t < bound n, v.c = tick t ∧ v.z = fun _ => false := by
  classical
  have cc := congrArg State.c eq
  have check (i : Nat) : v.z i = false ∧ (v.c i = true → before v.c i = true) := by
    have e := congrFun (congrArg State.z eq) i
    have c := congrFun cc i
    simp only [P,S] at e c
    by_cases out : i < bound n
    · rw [decide_eq_true out] at e
      cases hc : v.c i <;> cases hb : before v.c i <;> cases hz : v.z i <;>
        simp_all only [Bool.true_and,Bool.false_and,Bool.not_true,Bool.not_false,
          Bool.false_eq_true,Bool.true_eq_false,not_false_eq_true,true_implies,
          and_self, false_implies, and_true]
    · simp [out] at e
      simp [show ¬ i+1 < bound n by omega] at c
      exact ⟨e,by simp [c]⟩
  have missing : ∃ i, v.c i = false := by
    refine ⟨bound n-1, ?_⟩
    have h := congrFun cc (bound n-1)
    simpa [P,show ¬bound n-1+1 < bound n by omega] using h.symm
  let t := Nat.find missing
  have last : v.c (bound n-1) = false := by
    have h := congrFun cc (bound n-1)
    simpa [P,show ¬bound n-1+1 < bound n by omega] using h.symm
  have le : t ≤ bound n-1 := Nat.find_min' missing last
  refine ⟨t, by unfold bound at *; omega, ?_, funext (fun i => (check i).1)⟩
  funext i
  by_cases hi : i < t
  · have nz := Nat.find_min missing hi
    simp [tick,hi]
    cases e : v.c i with
    | false => exact (nz e).elim
    | true => rfl
  · have zero : ∀ j, v.c (t+j) = false := by
      intro j
      induction j with
      | zero => exact Nat.find_spec missing
      | succ j ih =>
        have h := (check (t+j+1)).2
        simp [before,ih] at h
        exact h
    rw [show v.c i = false by simpa [Nat.add_sub_of_le (Nat.le_of_not_lt hi)] using zero (i-t)]
    simp [tick,hi]

theorem clockNext (n : Nat) (l : Chain) (v : State) (t : Nat)
    (lt : t < bound n) (hc : v.c = tick t) : (S n l v).c = tick (t+1) := by
  funext i
  simp only [S, hc, shift, tick]
  by_cases hi : i < t+1
  · simp [hi,show i < bound n by omega]
  · simp [hi]

theorem forward (n : Nat) (l : Chain) (ok : legal n l) (t : Nat) (lt : t < bound n) :
    S n l (word n l t) = word n l (t+1) := by
  apply State.ext
  · exact clockNext n l _ t lt rfl
  · funext i
    simp only [S,word,shift,tick]
    by_cases hi : i < t
    · simp [hi,show i < t+1 by omega]
    · simp [hi]
  · exact dataNext t l ok _ (fun _ _ => rfl)
  · exact yNext n l ok t

theorem backward (n : Nat) (l : Chain) (ok : legal n l) (t : Nat) (lt : t < bound n) :
    P n l (word n l (t+1)) = word n l t := by
  apply State.ext
  · funext i
    by_cases hi : i < t
    · simp [P,word,tick,hi,show i+1 < bound n by omega]
    · simp [P,word,tick,hi]
  · rfl
  · exact dataPrev t l n ok
  · exact yPrev n l t lt

theorem edgeIff (n : Nat) (l : Chain) (ok : legal n l) (v w : State) :
    (S n l v = w ∧ P n l w = v) ↔
      ∃ t < bound n, v = word n l t ∧ w = word n l (t+1) := by
  constructor
  · rintro ⟨rfl,h⟩
    obtain ⟨t,lt,hc,hz⟩ := onlyClock n l v h
    have next := clockNext n l v t lt hc
    have dx := congrArg State.x h
    change px n l (S n l v).c (sx n l v.c v.x) = v.x at dx
    rw [next,hc] at dx
    have hx := dataCorrect t l ok v.x dx
    have dy := congrArg State.y h
    change py n (S n l v).c (sy n v.c v.x v.y) = v.y at dy
    rw [next,hc,hx] at dy
    have eq : v = word n l t := State.ext hc hz hx (yOnly n l ok t lt v.y dy)
    exact ⟨t,lt,eq,by rw [eq,forward n l ok t lt]⟩
  · rintro ⟨t,lt,rfl,rfl⟩
    exact ⟨forward n l ok t lt,backward n l ok t lt⟩

def origin : State := ⟨fun _ => false, fun _ => false, fun _ => false, fun _ => false⟩

theorem start (n : Nat) (l : Chain) (ok : legal n l) :
    word n l 0 = origin ∧ P n l origin = origin := by
  have z : dataAt l 0 = fun _ => false := by
    induction l with
    | nil => rfl
    | cons e l ih =>
      obtain ⟨ok,_,_,_,_,_,dp,du,_,_⟩ := ok
      funext i
      simp [dataAt,ih ok,show ¬e.late ≤ 0 by omega]
  constructor
  · apply State.ext
    · funext i; simp [word,tick,origin]
    · rfl
    · exact z
    · funext i; simp [word,outAt,origin]
  · apply State.ext
    · funext i; simp [P,origin]
    · rfl
    · funext i; simp [P,origin,px]
    · funext i; simp [P,origin,py]

theorem colour (n : Nat) (pos : 0 < n) (l : Chain) (ok : legal n l) :
    (word n l (bound n)).y (n-1) = decide (l.length % 2 = 1) := by
  have endTime : n-1 < n ∧ n+3+(n-1) ≤ bound n := by unfold bound; omega
  simp only [word,outAt,decide_eq_true endTime, Bool.true_and,
    show n-1+1 = n by omega,finalBit l ok]

theorem indexUnique {n : Nat} {l : Chain} {t u : Nat} (e : word n l t = word n l u) : t = u := by
  have cmp (i : Nat) := congrFun (congrArg State.c e) i
  have a := cmp t
  have b := cmp u
  simp [word,tick] at a b
  omega

def answer (n : Nat) (l : Chain) (v : State) : Prop :=
  v ≠ origin ∧ ¬ (P n l (S n l v) = v ↔ S n l (P n l v) = v)

theorem unique (n : Nat) (l : Chain) (ok : legal n l) (v : State) :
    answer n l v ↔ v = word n l (bound n) := by
  have h0 := (start n l ok).1
  have incoming : ∀ j, 0 < j → j ≤ bound n →
      S n l (P n l (word n l j)) = word n l j := by
    rintro (_|j) hj le
    · omega
    · rw [backward n l ok j le,forward n l ok j le]
  constructor
  · rintro ⟨other,one⟩
    by_cases out : P n l (S n l v) = v
    · obtain ⟨t,lt,rfl,_⟩ := (edgeIff n l ok v _).mp ⟨rfl,out⟩
      have pos : 0 < t := Nat.pos_of_ne_zero (by intro e; subst t; exact other h0)
      exact False.elim (one (iff_of_true out (incoming t pos (by omega))))
    · have inc : S n l (P n l v) = v := by
        by_contra bad
        exact one (iff_of_false out bad)
      obtain ⟨t,lt,_,rfl⟩ := (edgeIff n l ok _ v).mp ⟨inc,rfl⟩
      have last : t+1 = bound n := by
        by_contra diff
        have step : t+1 < bound n := by omega
        exact out (by rw [forward n l ok _ step,backward n l ok _ step])
      rw [last]
  · rintro rfl
    have pos : 0 < bound n := by unfold bound; omega
    constructor
    · intro eq
      have bad := indexUnique (eq.trans h0.symm)
      omega
    · intro both
      have out := both.mpr (incoming _ pos (Nat.le_refl _))
      obtain ⟨t,lt,eq,_⟩ := (edgeIff n l ok _ _).mp ⟨rfl,out⟩
      have bad := indexUnique eq
      omega

inductive Block where | clock | check | data | parityBit

structure Ask where
  forward : Bool
  v : State
  block : Block
  i : Nat

def readAt (q : Ask) (v : State) : Bool :=
  match q.block with
  | .clock => v.c q.i
  | .check => v.z q.i
  | .data => v.x q.i
  | .parityBit => v.y q.i

def observe (n : Nat) (l : Chain) (q : Ask) :=
  readAt q (if q.forward then S n l q.v else P n l q.v)

def convert (n : Nat) (q : Ask) :=
  probe n q.v.c (if q.forward then q.v.x else fun _ => false) q.i

theorem oneBit {n : Nat} {l r : Chain} (q : Ask)
    (eq : reply n (convert n q) l = reply n (convert n q) r) :
    observe n l q = observe n r q := by
  obtain ⟨f,v,b,i⟩ := q
  cases f <;> cases b <;> simp only [observe,readAt,if_true,if_false,
    S,P,sx,px,convert,Bool.false_eq_true] at eq ⊢ <;> rw [eq]

inductive Tree : Nat → Type where
  | leaf (b : Bool) : Tree 0
  | ask {t : Nat} (q : Ask) (children : Bool → Tree t) : Tree (t+1)

def run (n : Nat) (l : Chain) : {t : Nat} → Tree t → Bool
  | _, .leaf b => b
  | _, .ask q children => run n l (children (observe n l q))

theorem collision {n t : Nat} (tr : Tree t) (past : Log) (x : Chain)
    (ok : legal n x) (w : survives n t past x) :
    ∃ l r, legal n l ∧ legal n r ∧ same n past x l ∧ same n past x r ∧
      l.length % 2 ≠ r.length % 2 ∧ run n l tr = run n r tr := by
  induction tr generalizing x past with
  | leaf b =>
    obtain ⟨y,hy,eq,diff⟩ := w
    exact ⟨x,y,ok,hy,(fun _ _ => rfl),eq,diff,rfl⟩
  | ask q children ih =>
    obtain ⟨y,hy,eq,stay⟩ := w (convert n q)
    obtain ⟨l,r,hl,hr,yl,yr,diff,equal⟩ := ih (observe n y q) _ y hy stay
    have left := oneBit q (yl _ List.mem_cons_self)
    have right := oneBit q (yr _ List.mem_cons_self)
    refine ⟨l,r,hl,hr,?_,?_,diff,?_⟩
    · exact fun p hp => (eq p hp).trans (yl p (List.mem_cons_of_mem _ hp))
    · exact fun p hp => (eq p hp).trans (yr p (List.mem_cons_of_mem _ hp))
    · rw [run,run,← left,← right]
      exact equal

theorem opposite {k : Nat} (hk : 11 ≤ k) (tr : Tree (k*(2^(2*k)/8))) :
    let n := 2^(2*k)
    ∃ l r v w, legal n l ∧ legal n r ∧ answer n l v ∧ answer n r w ∧
      v.y (n-1) ≠ w.y (n-1) ∧ run n l tr = run n r tr := by
  intro n
  obtain ⟨l,r,hl,hr,_,_,diff,equal⟩ := collision tr [] [] (by simp [legal]) (sharp k hk)
  have pos : 0 < n := Nat.two_pow_pos _
  refine ⟨l,r,_,_,hl,hr,(unique n l hl _).mpr rfl,(unique n r hr _).mpr rfl,?_,equal⟩
  rw [colour n pos l hl,colour n pos r hr]
  simp only [ne_eq,decide_eq_decide]
  omega

#print axioms start
#print axioms edgeIff
#print axioms unique
#print axioms opposite

end HiddenRows
