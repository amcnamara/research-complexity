import Local

namespace BinaryDepth
open HiddenRows

structure Query where
  fw : Bool
  v : Vertex
  addr : Address

def observeBit (n : ℕ) (x : Chain) (q : Query) :=
  read q.addr (propMap n x q.v q.fw)

def shift : Block → ℕ
  | .h2 => 2
  | .h4 => 4
  | _ => 0

def mask (n : ℕ) (q : Query) : Q :=
  probeAt n q.v.c q.v.rows q.fw q.addr.2 (shift q.addr.1)

theorem one {n : ℕ} (q : Query) {x y : Chain}
    (eq : reply n (mask n q) x = reply n (mask n q) y) :
    observeBit n x q = observeBit n y q := by
  obtain ⟨fw,v,tag,i⟩ := q
  cases fw <;> cases tag <;>
    simp only [mask,shift,observeBit,read,propMap,transfer,write,signals,
      if_true,Bool.false_eq_true,if_false] at eq ⊢ <;> rw [eq]

-- Depth is a budget. Branches may stop before it is exhausted.
inductive Tree : ℕ → Type where
  | stop {t : ℕ} (label : Bool) : Tree t
  | ask {t : ℕ} (q : Query) (children : Bool → Tree t) : Tree (t+1)

def history (n : ℕ) (x : Chain) : {t : ℕ} → Tree t → List (Query × Bool) × Bool
  | _, .stop b => ([],b)
  | _, .ask q children =>
    let a := observeBit n x q
    let r := history n x (children a)
    ((q,a)::r.1,r.2)

theorem stopEarly {n t : ℕ} {past : Log} {x : Chain}
    (valid : ok n x) (h : live n t past x) :
    ∃ y z, ok n y ∧ ok n z ∧ same n past x y ∧ same n past x z ∧
      y.length % 2 ≠ z.length % 2 := by
  induction t generalizing past x with
  | zero =>
    obtain ⟨z,hz,eq,par⟩ := h
    exact ⟨x,z,valid,hz,fun _ _ => rfl,eq,par⟩
  | succ t ih =>
    obtain ⟨a,ha,eq,stay⟩ := h ⟨0,fun _ => false,fun _ => false,fun _ => false⟩
    obtain ⟨y,z,hy,hz,sy,sz,d⟩ := ih ha stay
    exact ⟨y,z,hy,hz,fun q hq => (eq q hq).trans (sy q (List.mem_cons_of_mem _ hq)),
      fun q hq => (eq q hq).trans (sz q (List.mem_cons_of_mem _ hq)),d⟩

theorem agree {n t : ℕ} (tr : Tree t) (past : Log) (x : Chain)
    (valid : ok n x) (h : live n t past x) :
    ∃ y z, ok n y ∧ ok n z ∧ same n past x y ∧ same n past x z ∧
      y.length % 2 ≠ z.length % 2 ∧ history n y tr = history n z tr := by
  induction tr generalizing past x with
  | stop b =>
    obtain ⟨y,z,hy,hz,sy,sz,d⟩ := stopEarly valid h
    exact ⟨y,z,hy,hz,sy,sz,d,rfl⟩
  | ask q children ih =>
    obtain ⟨a,ha,eq,stay⟩ := h (mask n q)
    obtain ⟨y,z,hy,hz,sy,sz,d,out⟩ := ih (observeBit n a q) _ a ha stay
    have left := one q (sy _ List.mem_cons_self)
    have right := one q (sz _ List.mem_cons_self)
    refine ⟨y,z,hy,hz,?_,?_,d,?_⟩
    · exact fun u hu => (eq u hu).trans (sy u (List.mem_cons_of_mem _ hu))
    · exact fun u hu => (eq u hu).trans (sz u (List.mem_cons_of_mem _ hu))
    · simp only [history,← left,← right,out]

def promised (n : ℕ) (x : Chain) (v : Vertex) : Prop :=
  (∀ w, fits n w → ∀ fw, fits n (propMap n x w fw)) ∧
  (∀ fw a, localTwo n (fun w => read a (propMap n x w fw))) ∧
  fits n zero ∧ source n x ∧ fits n v ∧ (∀ w, endpoint n x w ↔ w = v)

theorem promise {n : ℕ} {x : Chain} (valid : ok n x) :
    promised n x (stateAt n x (L n)) :=
  ⟨stays valid,localMap n x,by rw [← stateZero valid]; exact fitsAt valid (Nat.zero_le _),
   sourceOK valid,fitsAt valid (Nat.le_refl _),uniqueEnd valid⟩

theorem transcript (k : ℕ) (tr : Tree (k*(scale k/8))) :
    let n := scale k
    ∃ x y v w, ok n x ∧ ok n y ∧ promised n x v ∧ promised n y w ∧
      firstBit n v ≠ firstBit n w ∧ history n x tr = history n y tr := by
  intro n
  obtain ⟨x,y,hx,hy,_,_,d,out⟩ := agree tr [] [] (by simp [ok,legal,ordered]) (depth k)
  have pos : 0 < n := by unfold n scale; positivity
  refine ⟨x,y,_,_,hx,hy,promise hx,promise hy,?_,out⟩
  rw [lastParity pos hx,lastParity pos hy]
  simp only [ne_eq,decide_eq_decide]
  omega

#print axioms one
#print axioms transcript
end BinaryDepth
